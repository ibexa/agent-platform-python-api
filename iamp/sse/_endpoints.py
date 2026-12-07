"""Streaming variants of the IAMP SSE endpoints.

Requests are built with the generated endpoint modules, so they stay in sync with the spec.
"""

from typing import Any

from ..api.executions import attach_execution_stream
from ..api.messages import attach_message_stream, send_message_stream
from ..client import AuthenticatedClient, Client
from ..models import SendMessagePayloadSchema
from ..types import UNSET
from ._stream import AsyncEventStream, EventStream, StreamRequest


def _request(kwargs: dict[str, Any]) -> StreamRequest:
    return StreamRequest(
        method=kwargs["method"].upper(),
        url=kwargs["url"],
        json=kwargs.get("json"),
        headers={
            k: v for k, v in kwargs.get("headers", {}).items() if k != "Content-Type"
        },
    )


def _execution(execution_id: int) -> StreamRequest:
    return _request(attach_execution_stream._get_kwargs(execution_id))


def _conversation(conversation_id: int) -> StreamRequest:
    return _request(attach_message_stream._get_kwargs(conversation_id))


def _message(
    conversation_id: int, body: SendMessagePayloadSchema, tenant_key: str | None
) -> StreamRequest:
    return _request(
        send_message_stream._get_kwargs(
            conversation_id,
            body=body,
            x_tenant_key=UNSET if tenant_key is None else tenant_key,
        )
    )


def stream_execution(
    client: AuthenticatedClient | Client, execution_id: int, **options: Any
) -> EventStream:
    """Watch an agent execution (`GET /executions/{execution_id}/stream`)."""
    return EventStream(client, _execution(execution_id), **options)


def astream_execution(
    client: AuthenticatedClient | Client, execution_id: int, **options: Any
) -> AsyncEventStream:
    return AsyncEventStream(client, _execution(execution_id), **options)


def stream_conversation(
    client: AuthenticatedClient | Client, conversation_id: int, **options: Any
) -> EventStream:
    """Watch the conversation's in-flight agent response (`GET .../messages/stream`)."""
    return EventStream(client, _conversation(conversation_id), **options)


def astream_conversation(
    client: AuthenticatedClient | Client, conversation_id: int, **options: Any
) -> AsyncEventStream:
    return AsyncEventStream(client, _conversation(conversation_id), **options)


def stream_message(
    client: AuthenticatedClient | Client,
    conversation_id: int,
    body: SendMessagePayloadSchema,
    *,
    tenant_key: str | None = None,
    **options: Any,
) -> EventStream:
    """Send a message and stream the agent's reply (`POST .../messages/stream`).

    A dropped connection is resumed with a `GET` on the same path, so the message is never re-sent.
    """
    return EventStream(
        client,
        _message(conversation_id, body, tenant_key),
        _conversation(conversation_id),
        **options,
    )


def astream_message(
    client: AuthenticatedClient | Client,
    conversation_id: int,
    body: SendMessagePayloadSchema,
    *,
    tenant_key: str | None = None,
    **options: Any,
) -> AsyncEventStream:
    return AsyncEventStream(
        client,
        _message(conversation_id, body, tenant_key),
        _conversation(conversation_id),
        **options,
    )
