from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.send_message_payload_schema import SendMessagePayloadSchema
from ...types import UNSET, Response, Unset


def _get_kwargs(
    conversation_id: int,
    *,
    body: SendMessagePayloadSchema,
    x_tenant_key: None | str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_tenant_key, Unset):
        headers["x-tenant-key"] = x_tenant_key

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/conversations/{conversation_id}/messages/stream".format(
            conversation_id=quote(str(conversation_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | None:
    if response.status_code == 200:
        return None

    if response.status_code == 401:
        return None

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Any]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    conversation_id: int,
    *,
    client: AuthenticatedClient,
    body: SendMessagePayloadSchema,
    x_tenant_key: None | str | Unset = UNSET,
) -> Response[Any]:
    """Send message stream

     Send a message to a conversation and stream the agent's response as SSE.

    The agent answers in prose unless ``response_format`` asks otherwise, as on
    the non-streaming send — an agent that declares an output schema is not held
    to it for a chat turn.

    Emits ``start``, then any of ``token`` / ``tool_call_start`` /
    ``tool_call_end`` / ``tool_call_error`` / ``mcp_auth_required`` /
    ``skill_load_start`` / ``skill_load_end`` / ``skill_load_error`` /
    ``message`` events during the run, then ``done`` once the message has
    been persisted. A knowledge-base skill load is reported by the
    ``skill_load_*`` frames instead of the ``tool_call_*`` ones; they share a
    ``run_id`` and carry ``skill_name``, plus ``skill_node_id`` and
    ``version_number`` for the published version served (null on a start
    whose name matches no skill, which then ends with ``skill_load_error``).
    ``tool_call_start`` carries ``mcp_server``: ``{id, name, icon_url}`` of the
    MCP server the call goes to, the same shape as on a stored tool result, or
    null for a tool no MCP server serves, such as a sub-agent. ``done`` carries
    ``message_id`` — the real, DB-assigned id
    of the assistant's reply, for use with ``POST .../fork`` — unlike the
    ``message_id`` on each ``message`` frame, which is LangChain's own id,
    assigned before that row exists. ``mcp_auth_required`` always accompanies
    (never replaces) a ``tool_call_error`` for the same call — it signals
    specifically that the failing tool's MCP server needs a per-user
    connection that doesn't exist yet, and carries ``mcp_connect_url`` — the
    frontend URL the user opens to establish it. Errors raised after the
    stream is opened are delivered in-band as ``event: error`` — the HTTP
    response itself stays 200. An organisation out of credits is refused that
    way too, with code ``insufficient_credits``, before the agent runs. A turn
    that runs past its time limit ends with code ``timeout``. When the server
    has no stream capacity left, the stream ends with code ``streaming_busy``
    and no ``id``, so the cursor is kept: reconnect with a ``GET`` to resume.

    The first ``message`` frame is **the caller's own message**, echoed back with
    ``role: "user"`` before the agent produces anything. It is there because a run
    is read by more than its sender — a second viewer, or the sender itself after a
    reconnect — and without it a run carries an answer with no visible prompt. A
    client that renders every ``message`` frame will therefore see the message it
    just sent: fold it into whatever was rendered optimistically rather than
    appending it twice. Its ``message_id`` is empty, unlike every other
    ``message`` frame: LangChain assigns one only when the turn is persisted, which
    has not happened yet, and an invented id would match nothing later. Match it on
    its content, which the sender knows because it just sent it.

    Every frame carries an ``id`` naming this run and the frame's position in it,
    *except* the terminal ``done``/``error``, which carry an empty ``id`` to reset
    the client's cursor — nothing follows them in this run, so a reconnect should
    ask for whatever is live rather than resume a run that has ended.

    The run is published to Redis by a task that outlives this request, and this
    response is simply the first subscriber to it — so losing this connection no
    longer aborts the run, and the client resumes with a ``GET`` on this same path,
    passing that id back as ``Last-Event-ID``. Any number of other viewers can
    watch the same run at once.

    Args:
        conversation_id (int):
        x_tenant_key (None | str | Unset):
        body (SendMessagePayloadSchema): Pydantic schema for sending a message to a conversation.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
    """

    kwargs = _get_kwargs(
        conversation_id=conversation_id,
        body=body,
        x_tenant_key=x_tenant_key,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


async def asyncio_detailed(
    conversation_id: int,
    *,
    client: AuthenticatedClient,
    body: SendMessagePayloadSchema,
    x_tenant_key: None | str | Unset = UNSET,
) -> Response[Any]:
    """Send message stream

     Send a message to a conversation and stream the agent's response as SSE.

    The agent answers in prose unless ``response_format`` asks otherwise, as on
    the non-streaming send — an agent that declares an output schema is not held
    to it for a chat turn.

    Emits ``start``, then any of ``token`` / ``tool_call_start`` /
    ``tool_call_end`` / ``tool_call_error`` / ``mcp_auth_required`` /
    ``skill_load_start`` / ``skill_load_end`` / ``skill_load_error`` /
    ``message`` events during the run, then ``done`` once the message has
    been persisted. A knowledge-base skill load is reported by the
    ``skill_load_*`` frames instead of the ``tool_call_*`` ones; they share a
    ``run_id`` and carry ``skill_name``, plus ``skill_node_id`` and
    ``version_number`` for the published version served (null on a start
    whose name matches no skill, which then ends with ``skill_load_error``).
    ``tool_call_start`` carries ``mcp_server``: ``{id, name, icon_url}`` of the
    MCP server the call goes to, the same shape as on a stored tool result, or
    null for a tool no MCP server serves, such as a sub-agent. ``done`` carries
    ``message_id`` — the real, DB-assigned id
    of the assistant's reply, for use with ``POST .../fork`` — unlike the
    ``message_id`` on each ``message`` frame, which is LangChain's own id,
    assigned before that row exists. ``mcp_auth_required`` always accompanies
    (never replaces) a ``tool_call_error`` for the same call — it signals
    specifically that the failing tool's MCP server needs a per-user
    connection that doesn't exist yet, and carries ``mcp_connect_url`` — the
    frontend URL the user opens to establish it. Errors raised after the
    stream is opened are delivered in-band as ``event: error`` — the HTTP
    response itself stays 200. An organisation out of credits is refused that
    way too, with code ``insufficient_credits``, before the agent runs. A turn
    that runs past its time limit ends with code ``timeout``. When the server
    has no stream capacity left, the stream ends with code ``streaming_busy``
    and no ``id``, so the cursor is kept: reconnect with a ``GET`` to resume.

    The first ``message`` frame is **the caller's own message**, echoed back with
    ``role: "user"`` before the agent produces anything. It is there because a run
    is read by more than its sender — a second viewer, or the sender itself after a
    reconnect — and without it a run carries an answer with no visible prompt. A
    client that renders every ``message`` frame will therefore see the message it
    just sent: fold it into whatever was rendered optimistically rather than
    appending it twice. Its ``message_id`` is empty, unlike every other
    ``message`` frame: LangChain assigns one only when the turn is persisted, which
    has not happened yet, and an invented id would match nothing later. Match it on
    its content, which the sender knows because it just sent it.

    Every frame carries an ``id`` naming this run and the frame's position in it,
    *except* the terminal ``done``/``error``, which carry an empty ``id`` to reset
    the client's cursor — nothing follows them in this run, so a reconnect should
    ask for whatever is live rather than resume a run that has ended.

    The run is published to Redis by a task that outlives this request, and this
    response is simply the first subscriber to it — so losing this connection no
    longer aborts the run, and the client resumes with a ``GET`` on this same path,
    passing that id back as ``Last-Event-ID``. Any number of other viewers can
    watch the same run at once.

    Args:
        conversation_id (int):
        x_tenant_key (None | str | Unset):
        body (SendMessagePayloadSchema): Pydantic schema for sending a message to a conversation.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
    """

    kwargs = _get_kwargs(
        conversation_id=conversation_id,
        body=body,
        x_tenant_key=x_tenant_key,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)
