"""Incremental Server-Sent Events decoder, following the WHATWG HTML specification."""

import json
from collections.abc import Iterable, Iterator
from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True, slots=True)
class ServerSentEvent:
    """A single dispatched SSE frame.

    ``id`` is the stream's *last event ID* at dispatch time: ``""`` means no cursor
    (never set, or reset by a frame carrying an empty ``id``).
    """

    event: str = "message"
    data: str = ""
    id: str = ""
    retry: int | None = None

    def json(self) -> Any:
        """Decode ``data`` as JSON."""
        return json.loads(self.data)


class SSEDecoder:
    """Feed it lines (without terminators); it returns an event whenever a frame completes."""

    def __init__(self) -> None:
        self._event = ""
        self._data: list[str] = []
        self._last_id = ""
        self._retry: int | None = None
        self._first_line = True

    def decode(self, line: str) -> ServerSentEvent | None:
        if self._first_line:
            self._first_line = False
            line = line.removeprefix("\ufeff")

        if line == "":
            return self._dispatch()
        if line.startswith(":"):
            return None

        field, sep, value = line.partition(":")
        if sep:
            value = value.removeprefix(" ")

        if field == "event":
            self._event = value
        elif field == "data":
            self._data.append(value)
        elif field == "id":
            if "\0" not in value:
                self._last_id = value
        elif field == "retry" and value.isascii() and value.isdigit():
            self._retry = int(value)
        return None

    def _dispatch(self) -> ServerSentEvent | None:
        event, self._event = self._event or "message", ""
        data, self._data = self._data, []
        if not data:
            # A frame without data (e.g. only `retry:`) is not an event; the retry carries over.
            return None
        retry, self._retry = self._retry, None
        return ServerSentEvent(
            event=event, data="\n".join(data), id=self._last_id, retry=retry
        )


def decode_lines(lines: Iterable[str]) -> Iterator[ServerSentEvent]:
    decoder = SSEDecoder()
    for line in lines:
        if (event := decoder.decode(line)) is not None:
            yield event
