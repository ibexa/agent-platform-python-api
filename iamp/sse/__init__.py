"""High-level Server-Sent Events support for the IAMP streaming endpoints.

Hand-written: `scripts/generate.sh` preserves this package when regenerating the client.
"""

from ._decoder import ServerSentEvent, SSEDecoder, decode_lines
from ._endpoints import (
    astream_conversation,
    astream_execution,
    astream_message,
    stream_conversation,
    stream_execution,
    stream_message,
)
from ._stream import (
    TERMINAL_EVENTS,
    AsyncEventStream,
    EventStream,
    EventType,
    StreamInterruptedError,
    StreamRequest,
)

__all__ = [
    "TERMINAL_EVENTS",
    "AsyncEventStream",
    "EventStream",
    "EventType",
    "SSEDecoder",
    "ServerSentEvent",
    "StreamInterruptedError",
    "StreamRequest",
    "astream_conversation",
    "astream_execution",
    "astream_message",
    "decode_lines",
    "stream_conversation",
    "stream_execution",
    "stream_message",
]
