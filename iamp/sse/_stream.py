"""Resilient Server-Sent Events consumption on top of the generated client."""

import asyncio
import time
from collections.abc import AsyncIterator, Iterator
from dataclasses import dataclass, field
from enum import StrEnum
from types import TracebackType
from typing import Any, Self

import httpx2

from ..client import AuthenticatedClient, Client
from ..errors import UnexpectedStatus
from ._decoder import ServerSentEvent, SSEDecoder


class EventType(StrEnum):
    """Event names emitted by the IAMP streaming endpoints."""

    START = "start"  # conversation messages
    QUEUED = "queued"  # executions
    STARTED = "started"  # executions
    TOKEN = "token"
    TOOL_CALL_START = "tool_call_start"
    TOOL_CALL_END = "tool_call_end"
    TOOL_CALL_ERROR = "tool_call_error"
    MCP_AUTH_REQUIRED = "mcp_auth_required"
    MESSAGE = "message"
    DONE = "done"
    ERROR = "error"
    NO_ACTIVE_RUN = "no_active_run"


TERMINAL_EVENTS = frozenset({EventType.DONE, EventType.ERROR, EventType.NO_ACTIVE_RUN})
_BUSY_CODE = "streaming_busy"


class StreamInterruptedError(Exception):
    """The connection ended before a terminal event and reconnect attempts ran out."""


@dataclass(frozen=True, slots=True)
class StreamRequest:
    """How to open (or resume) a stream. Resuming is always a GET carrying ``Last-Event-ID``."""

    method: str
    url: str
    json: Any = None
    headers: dict[str, str] = field(default_factory=dict)


def _is_busy(event: ServerSentEvent) -> bool:
    if event.event != EventType.ERROR:
        return False
    try:
        payload = event.json()
    except ValueError:
        return False
    return isinstance(payload, dict) and payload.get("code") == _BUSY_CODE


def _request_kwargs(
    request: StreamRequest, last_event_id: str, read_timeout: float | None
) -> dict[str, Any]:
    headers = {**request.headers, "Accept": "text/event-stream"}
    if last_event_id:
        headers["Last-Event-ID"] = last_event_id
    return {
        "headers": headers,
        "json": request.json,
        "timeout": httpx2.Timeout(10.0, read=read_timeout),
    }


class _Session:
    """Reconnect bookkeeping shared by the sync and async streams."""

    def __init__(
        self,
        initial: StreamRequest,
        resume: StreamRequest,
        *,
        last_event_id: str | None,
        max_reconnects: int,
        reconnect_delay: float,
        read_timeout: float | None,
    ) -> None:
        self.resume = resume
        self.max_reconnects = max_reconnects
        self.delay = reconnect_delay
        self.read_timeout = read_timeout
        self.last_event_id = last_event_id or ""
        self.request = resume if last_event_id else initial
        self.attempts = 0

    def kwargs(self) -> dict[str, Any]:
        return _request_kwargs(self.request, self.last_event_id, self.read_timeout)

    def observe(self, event: ServerSentEvent) -> None:
        self.last_event_id = event.id
        if not _is_busy(event):
            self.attempts = 0
        if event.retry is not None:
            self.delay = event.retry / 1000

    def should_swallow(self, event: ServerSentEvent) -> bool:
        """A `streaming_busy` error keeps the cursor: reconnect instead of surfacing it, while we can."""
        return _is_busy(event) and self.attempts < self.max_reconnects

    def prepare_reconnect(self, cause: BaseException | None) -> float:
        if self.attempts >= self.max_reconnects:
            message = "Event stream ended before a terminal event"
            raise StreamInterruptedError(message) from cause
        self.attempts += 1
        self.request = self.resume
        return self.delay


def _check_status(response: httpx2.Response) -> None:
    if response.status_code != 200:
        response.read()
        raise UnexpectedStatus(response.status_code, response.content)


class EventStream:
    """Iterate over `ServerSentEvent`s of an IAMP stream, reconnecting transparently.

    On a dropped connection the stream resumes with the last received event id, so no event
    is duplicated or lost. Iteration stops after the terminal event (`done`, `error` or
    `no_active_run`); `StreamInterruptedError` is raised if the stream cannot be resumed.
    Use it as a context manager (or call `close`) to release the connection early.
    """

    def __init__(
        self,
        client: AuthenticatedClient | Client,
        initial: StreamRequest,
        resume: StreamRequest | None = None,
        *,
        last_event_id: str | None = None,
        max_reconnects: int = 5,
        reconnect_delay: float = 1.0,
        read_timeout: float | None = None,
    ) -> None:
        self._client = client
        self._session = _Session(
            initial,
            resume or initial,
            last_event_id=last_event_id,
            max_reconnects=max_reconnects,
            reconnect_delay=reconnect_delay,
            read_timeout=read_timeout,
        )
        self._events = self._run()

    @property
    def last_event_id(self) -> str:
        """The resume cursor; empty when the stream has ended or has not yet produced one."""
        return self._session.last_event_id

    def __iter__(self) -> Self:
        return self

    def __next__(self) -> ServerSentEvent:
        return next(self._events)

    def __enter__(self) -> Self:
        return self

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc: BaseException | None,
        tb: TracebackType | None,
    ) -> None:
        self.close()

    def close(self) -> None:
        self._events.close()

    def result(self) -> ServerSentEvent:
        """Consume the stream and return its terminal event."""
        with self:
            last: ServerSentEvent | None = None
            for event in self:
                last = event
        if last is None or last.event not in TERMINAL_EVENTS:
            message = "Event stream ended before a terminal event"
            raise StreamInterruptedError(message)
        return last

    def _run(self) -> Iterator[ServerSentEvent]:
        http = self._client.get_httpx_client()
        session = self._session
        while True:
            decoder = SSEDecoder()
            cause: BaseException | None = None
            try:
                with http.stream(
                    session.request.method, session.request.url, **session.kwargs()
                ) as response:
                    _check_status(response)
                    for line in response.iter_lines():
                        event = decoder.decode(line)
                        if event is None:
                            continue
                        session.observe(event)
                        if session.should_swallow(event):
                            break
                        yield event
                        if event.event in TERMINAL_EVENTS:
                            return
            except httpx2.TransportError as exc:
                cause = exc
            time.sleep(session.prepare_reconnect(cause))


class AsyncEventStream:
    """Async counterpart of `EventStream`; use with `async for` and `async with`."""

    def __init__(
        self,
        client: AuthenticatedClient | Client,
        initial: StreamRequest,
        resume: StreamRequest | None = None,
        *,
        last_event_id: str | None = None,
        max_reconnects: int = 5,
        reconnect_delay: float = 1.0,
        read_timeout: float | None = None,
    ) -> None:
        self._client = client
        self._session = _Session(
            initial,
            resume or initial,
            last_event_id=last_event_id,
            max_reconnects=max_reconnects,
            reconnect_delay=reconnect_delay,
            read_timeout=read_timeout,
        )
        self._events = self._run()

    @property
    def last_event_id(self) -> str:
        return self._session.last_event_id

    def __aiter__(self) -> Self:
        return self

    async def __anext__(self) -> ServerSentEvent:
        return await self._events.__anext__()

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(
        self,
        exc_type: type[BaseException] | None,
        exc: BaseException | None,
        tb: TracebackType | None,
    ) -> None:
        await self.aclose()

    async def aclose(self) -> None:
        await self._events.aclose()

    async def result(self) -> ServerSentEvent:
        """Consume the stream and return its terminal event."""
        last: ServerSentEvent | None = None
        async with self:
            async for event in self:
                last = event
        if last is None or last.event not in TERMINAL_EVENTS:
            message = "Event stream ended before a terminal event"
            raise StreamInterruptedError(message)
        return last

    async def _run(self) -> AsyncIterator[ServerSentEvent]:
        http = self._client.get_async_httpx_client()
        session = self._session
        while True:
            decoder = SSEDecoder()
            cause: BaseException | None = None
            try:
                async with http.stream(
                    session.request.method, session.request.url, **session.kwargs()
                ) as response:
                    if response.status_code != 200:
                        await response.aread()
                        raise UnexpectedStatus(response.status_code, response.content)
                    async for line in response.aiter_lines():
                        event = decoder.decode(line)
                        if event is None:
                            continue
                        session.observe(event)
                        if session.should_swallow(event):
                            break
                        yield event
                        if event.event in TERMINAL_EVENTS:
                            return
            except httpx2.TransportError as exc:
                cause = exc
            await asyncio.sleep(session.prepare_reconnect(cause))
