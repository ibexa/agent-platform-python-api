import asyncio

import httpx2
import pytest

from iamp import AuthenticatedClient
from iamp.errors import UnexpectedStatus
from iamp.models import SendMessagePayloadSchema
from iamp.sse import (
    EventType,
    ServerSentEvent,
    StreamInterruptedError,
    astream_execution,
    decode_lines,
    stream_execution,
    stream_message,
)

BASE_URL = "https://iamp.test"
HEADERS = {"Authorization": "Bearer t"}


def frames(*parts: str) -> bytes:
    return "".join(parts).encode()


class Broken(httpx2.SyncByteStream, httpx2.AsyncByteStream):
    """Delivers `body`, then drops the connection."""

    def __init__(self, body: bytes) -> None:
        self.body = body

    def __iter__(self):
        yield self.body
        raise httpx2.ReadError("connection dropped")

    async def __aiter__(self):
        yield self.body
        raise httpx2.ReadError("connection dropped")


def make_client(handler) -> AuthenticatedClient:
    client = AuthenticatedClient(base_url=BASE_URL, token="t")
    transport = httpx2.MockTransport(handler)
    client.set_httpx_client(
        httpx2.Client(base_url=BASE_URL, headers=HEADERS, transport=transport)
    )
    client.set_async_httpx_client(
        httpx2.AsyncClient(base_url=BASE_URL, headers=HEADERS, transport=transport)
    )
    return client


def done_response() -> httpx2.Response:
    return httpx2.Response(200, content=frames("event: done\nid:\ndata: {}\n\n"))


def test_decoder_follows_the_spec():
    raw = [
        "\ufeff: comment",
        "event: token",
        "id: 1",
        "data: a",
        "data:b",
        "",
        "retry: 250",
        "",
        "data: no-space",
        "",
        "event: orphan",
        "",
        "id:",
        "data: reset",
        "",
    ]
    assert list(decode_lines(raw)) == [
        ServerSentEvent(event="token", data="a\nb", id="1"),
        ServerSentEvent(event="message", data="no-space", id="1", retry=250),
        ServerSentEvent(event="message", data="reset", id=""),
    ]


def test_stream_execution_yields_events_until_terminal():
    seen = []

    def handler(request: httpx2.Request) -> httpx2.Response:
        seen.append(request)
        body = frames(
            "event: queued\nid: e:1\ndata: {}\n\n",
            'event: token\nid: e:2\ndata: {"text": "hi"}\n\n',
            'event: done\nid:\ndata: {"status": "completed"}\n\n',
            "event: token\ndata: never-read\n\n",
        )
        return httpx2.Response(200, content=body)

    stream = stream_execution(make_client(handler), 7)
    events = list(stream)

    assert [e.event for e in events] == ["queued", "token", "done"]
    assert events[2].json() == {"status": "completed"}
    assert stream.last_event_id == ""
    assert seen[0].url.path == "/api/v1/executions/7/stream"
    assert seen[0].headers["Authorization"] == "Bearer t"
    assert seen[0].headers["Accept"] == "text/event-stream"


def test_reconnects_with_last_event_id():
    requests = []

    def handler(request: httpx2.Request) -> httpx2.Response:
        requests.append(request)
        if len(requests) == 1:
            return httpx2.Response(
                200, stream=Broken(frames("event: token\nid: e:1\ndata: 1\n\n"))
            )
        return done_response()

    events = list(stream_execution(make_client(handler), 7, reconnect_delay=0))

    assert [e.event for e in events] == ["token", "done"]
    assert "Last-Event-ID" not in requests[0].headers
    assert requests[1].headers["Last-Event-ID"] == "e:1"


def test_streaming_busy_is_retried_not_surfaced():
    requests = []

    def handler(request: httpx2.Request) -> httpx2.Response:
        requests.append(request)
        if len(requests) == 1:
            return httpx2.Response(
                200,
                content=frames(
                    "id: e:1\nevent: token\ndata: 1\n\n",
                    'event: error\ndata: {"code": "streaming_busy"}\n\n',
                ),
            )
        return done_response()

    events = list(stream_execution(make_client(handler), 7, reconnect_delay=0))

    assert [e.event for e in events] == ["token", "done"]
    assert requests[1].headers["Last-Event-ID"] == "e:1"


def test_gives_up_after_max_reconnects():
    def handler(_: httpx2.Request) -> httpx2.Response:
        return httpx2.Response(200, content=b"")

    with pytest.raises(StreamInterruptedError):
        list(
            stream_execution(
                make_client(handler), 7, max_reconnects=2, reconnect_delay=0
            )
        )


def test_unexpected_status_is_raised():
    def handler(_: httpx2.Request) -> httpx2.Response:
        return httpx2.Response(401, json={"detail": "nope"})

    with pytest.raises(UnexpectedStatus) as info:
        list(stream_execution(make_client(handler), 7))
    assert info.value.status_code == 401


def test_result_returns_terminal_event():
    def handler(_: httpx2.Request) -> httpx2.Response:
        return httpx2.Response(
            200, content=frames("event: no_active_run\ndata: {}\n\n")
        )

    assert (
        stream_execution(make_client(handler), 7).result().event
        == EventType.NO_ACTIVE_RUN
    )


def test_stream_message_posts_once_then_resumes_with_get():
    requests = []

    def handler(request: httpx2.Request) -> httpx2.Response:
        requests.append(request)
        if len(requests) == 1:
            return httpx2.Response(
                200, stream=Broken(frames("event: start\nid: r:1\ndata: {}\n\n"))
            )
        return done_response()

    body = SendMessagePayloadSchema(content="hello")
    events = list(
        stream_message(
            make_client(handler), 3, body, tenant_key="acme", reconnect_delay=0
        )
    )

    assert [e.event for e in events] == ["start", "done"]
    assert [r.method for r in requests] == ["POST", "GET"]
    assert requests[0].headers["x-tenant-key"] == "acme"
    assert b"hello" in requests[0].content
    assert requests[1].headers["Last-Event-ID"] == "r:1"
    assert requests[1].content == b""


def test_async_stream_reconnects():
    requests = []

    def handler(request: httpx2.Request) -> httpx2.Response:
        requests.append(request)
        if len(requests) == 1:
            return httpx2.Response(
                200, stream=Broken(frames("event: token\nid: e:1\ndata: 1\n\n"))
            )
        return done_response()

    async def consume():
        async with astream_execution(
            make_client(handler), 7, reconnect_delay=0
        ) as stream:
            return [event async for event in stream]

    events = asyncio.run(consume())

    assert [e.event for e in events] == ["token", "done"]
    assert requests[1].headers["Last-Event-ID"] == "e:1"
