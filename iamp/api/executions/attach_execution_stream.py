from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...types import UNSET, Response, Unset


def _get_kwargs(
    execution_id: int,
    *,
    last_event_id: None | str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(last_event_id, Unset):
        headers["Last-Event-ID"] = last_event_id

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/executions/{execution_id}/stream".format(
            execution_id=quote(str(execution_id), safe=""),
        ),
    }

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
    execution_id: int,
    *,
    client: AuthenticatedClient,
    last_event_id: None | str | Unset = UNSET,
) -> Response[Any]:
    """Attach execution stream

     Watch an agent execution as it runs.

    Emits `queued` while the execution is still waiting for a worker, then
    `started` once one has taken it and created its conversation, then the
    agent's own frames — any of `token` / `tool_call_start` / `tool_call_end` /
    `tool_call_error` / `mcp_auth_required` / `skill_load_start` /
    `skill_load_end` / `skill_load_error` / `message` — and finally `done`,
    carrying the terminal `status`, the `result` and the `response_format` it is
    in. So a client learns the outcome from the stream itself and needs no
    follow-up request. `tool_call_start` carries `mcp_server`: `{id, name,
    icon_url}` of the MCP server the call goes to, the same shape as on
    `trace_step_started`, or null for a tool no MCP server serves, such as a
    sub-agent.

    Alongside them come the run's trace, step by step: `trace_step_started` when
    a step starts, with what it was started with, and `trace_step_finished`
    when it ends, with its final `type`, `status`, `input` and result (a model
    step's `input`, the tool calls it asked for, is known only then). Both carry the
    step's `id` and the same fields as a step of `GET
    /executions/{execution_id}/trace`, so a client can switch from the live view
    to the stored one without matching on anything else. A step still running
    when the attempt ends gets `trace_step_finished` as `interrupted` before
    `done`. A retried run starts its stream over with each attempt.

    The stream is best effort. If it lost any frame on the way (Redis
    unreachable for a while), `done` carries `frames_lost: true`: read the
    trace and the conversation instead of trusting what was streamed.

    Read-only, and deliberately weaker than triggering one: watching a run must
    not require the right to start one. It consumes no credits, starts nothing,
    and any number of clients may call it at once — a second browser tab, or the
    same client resuming after a dropped connection.

    Send `Last-Event-ID` to resume. Every frame except the terminal one carries
    an `id` naming its position, and a reconnect carries on from the frame after
    it — no duplicate, no gap — through to `done`. That is what lets a client keep
    *appending* streamed output after a dropped connection rather than starting
    the run's output over. An id this API did not issue is ignored and the run
    replayed from its start.

    The terminal `done` (and any `error`) carries an *empty* `id`, which resets the
    client's cursor: nothing follows it, so an auto-reconnecting client comes back
    without one instead of pinning itself to a run that has ended.

    Always `200`. When there is nothing to serve — the run finished long enough ago
    that its stream has expired, or no worker picked it up while this connection
    waited — the single frame `event: no_active_run` is returned and the response
    ends, so a client needs no status-code handling to tell that apart from any
    other outcome. Fall back to `GET /executions/{execution_id}` there: the row is
    committed before the terminal frame is published, so by then the status and
    result are already readable.

    When the server has no stream capacity left, the stream ends with an `error`
    frame with code `streaming_busy` and no `id`, so the cursor is kept:
    reconnect to resume.

    Args:
        execution_id (int):
        last_event_id (None | str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
    """

    kwargs = _get_kwargs(
        execution_id=execution_id,
        last_event_id=last_event_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


async def asyncio_detailed(
    execution_id: int,
    *,
    client: AuthenticatedClient,
    last_event_id: None | str | Unset = UNSET,
) -> Response[Any]:
    """Attach execution stream

     Watch an agent execution as it runs.

    Emits `queued` while the execution is still waiting for a worker, then
    `started` once one has taken it and created its conversation, then the
    agent's own frames — any of `token` / `tool_call_start` / `tool_call_end` /
    `tool_call_error` / `mcp_auth_required` / `skill_load_start` /
    `skill_load_end` / `skill_load_error` / `message` — and finally `done`,
    carrying the terminal `status`, the `result` and the `response_format` it is
    in. So a client learns the outcome from the stream itself and needs no
    follow-up request. `tool_call_start` carries `mcp_server`: `{id, name,
    icon_url}` of the MCP server the call goes to, the same shape as on
    `trace_step_started`, or null for a tool no MCP server serves, such as a
    sub-agent.

    Alongside them come the run's trace, step by step: `trace_step_started` when
    a step starts, with what it was started with, and `trace_step_finished`
    when it ends, with its final `type`, `status`, `input` and result (a model
    step's `input`, the tool calls it asked for, is known only then). Both carry the
    step's `id` and the same fields as a step of `GET
    /executions/{execution_id}/trace`, so a client can switch from the live view
    to the stored one without matching on anything else. A step still running
    when the attempt ends gets `trace_step_finished` as `interrupted` before
    `done`. A retried run starts its stream over with each attempt.

    The stream is best effort. If it lost any frame on the way (Redis
    unreachable for a while), `done` carries `frames_lost: true`: read the
    trace and the conversation instead of trusting what was streamed.

    Read-only, and deliberately weaker than triggering one: watching a run must
    not require the right to start one. It consumes no credits, starts nothing,
    and any number of clients may call it at once — a second browser tab, or the
    same client resuming after a dropped connection.

    Send `Last-Event-ID` to resume. Every frame except the terminal one carries
    an `id` naming its position, and a reconnect carries on from the frame after
    it — no duplicate, no gap — through to `done`. That is what lets a client keep
    *appending* streamed output after a dropped connection rather than starting
    the run's output over. An id this API did not issue is ignored and the run
    replayed from its start.

    The terminal `done` (and any `error`) carries an *empty* `id`, which resets the
    client's cursor: nothing follows it, so an auto-reconnecting client comes back
    without one instead of pinning itself to a run that has ended.

    Always `200`. When there is nothing to serve — the run finished long enough ago
    that its stream has expired, or no worker picked it up while this connection
    waited — the single frame `event: no_active_run` is returned and the response
    ends, so a client needs no status-code handling to tell that apart from any
    other outcome. Fall back to `GET /executions/{execution_id}` there: the row is
    committed before the terminal frame is published, so by then the status and
    result are already readable.

    When the server has no stream capacity left, the stream ends with an `error`
    frame with code `streaming_busy` and no `id`, so the cursor is kept:
    reconnect to resume.

    Args:
        execution_id (int):
        last_event_id (None | str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
    """

    kwargs = _get_kwargs(
        execution_id=execution_id,
        last_event_id=last_event_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)
