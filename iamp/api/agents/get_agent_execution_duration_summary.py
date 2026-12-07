from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.agent_execution_duration_summary_response_schema import (
    AgentExecutionDurationSummaryResponseSchema,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    agent_id: int,
    *,
    daterange: None | str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_daterange: None | str | Unset
    if isinstance(daterange, Unset):
        json_daterange = UNSET
    else:
        json_daterange = daterange
    params["daterange"] = json_daterange

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/agents/{agent_id}/executions/duration-summary".format(
            agent_id=quote(str(agent_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> AgentExecutionDurationSummaryResponseSchema | Any | None:
    if response.status_code == 200:
        response_200 = AgentExecutionDurationSummaryResponseSchema.from_dict(
            response.json()
        )

        return response_200

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 401:
        response_401 = cast(Any, None)
        return response_401

    if response.status_code == 404:
        response_404 = cast(Any, None)
        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[AgentExecutionDurationSummaryResponseSchema | Any]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    agent_id: int,
    *,
    client: AuthenticatedClient,
    daterange: None | str | Unset = UNSET,
) -> Response[AgentExecutionDurationSummaryResponseSchema | Any]:
    """Get Agent Execution Duration Summary

     Get execution duration statistics and a per-user breakdown for an agent.

    `overall` aggregates average/min/max duration (in seconds) across every execution
    of this agent that reached a terminal state with a recorded duration;
    PENDING/STARTED runs are excluded from both `count` and the average, since neither
    has a meaningful duration yet. `by_user` breaks the same population down by the
    user who created each execution — a null `user_id` groups executions with no
    attributed creator (e.g. scheduler-triggered runs). Pair `by_user` with the
    credits-per-user breakdown from `GET /credits/usage?dimension=USER&agent_id=...`
    by matching on `user_id` to build a combined per-user usage table (owner/admin
    only, as that endpoint is); this endpoint carries no user identity of its own.
    Optionally narrowed to `daterange`. An owner or admin sees every execution of
    the agent; a member sees only the executions they created, so `by_user` holds
    at most their own row.

    Args:
        agent_id (int):
        daterange (None | str | Unset): Date range as 'start,end' (ISO 8601 dates). Either part
            can be omitted, e.g. '2024-01-01,2024-12-31', '2024-01-01,' or ',2024-12-31'. A single
            date without a comma (e.g. '2024-01-01') is also accepted and sets date_from with an open-
            ended date_to.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgentExecutionDurationSummaryResponseSchema | Any]
    """

    kwargs = _get_kwargs(
        agent_id=agent_id,
        daterange=daterange,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    agent_id: int,
    *,
    client: AuthenticatedClient,
    daterange: None | str | Unset = UNSET,
) -> AgentExecutionDurationSummaryResponseSchema | Any | None:
    """Get Agent Execution Duration Summary

     Get execution duration statistics and a per-user breakdown for an agent.

    `overall` aggregates average/min/max duration (in seconds) across every execution
    of this agent that reached a terminal state with a recorded duration;
    PENDING/STARTED runs are excluded from both `count` and the average, since neither
    has a meaningful duration yet. `by_user` breaks the same population down by the
    user who created each execution — a null `user_id` groups executions with no
    attributed creator (e.g. scheduler-triggered runs). Pair `by_user` with the
    credits-per-user breakdown from `GET /credits/usage?dimension=USER&agent_id=...`
    by matching on `user_id` to build a combined per-user usage table (owner/admin
    only, as that endpoint is); this endpoint carries no user identity of its own.
    Optionally narrowed to `daterange`. An owner or admin sees every execution of
    the agent; a member sees only the executions they created, so `by_user` holds
    at most their own row.

    Args:
        agent_id (int):
        daterange (None | str | Unset): Date range as 'start,end' (ISO 8601 dates). Either part
            can be omitted, e.g. '2024-01-01,2024-12-31', '2024-01-01,' or ',2024-12-31'. A single
            date without a comma (e.g. '2024-01-01') is also accepted and sets date_from with an open-
            ended date_to.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgentExecutionDurationSummaryResponseSchema | Any
    """

    return sync_detailed(
        agent_id=agent_id,
        client=client,
        daterange=daterange,
    ).parsed


async def asyncio_detailed(
    agent_id: int,
    *,
    client: AuthenticatedClient,
    daterange: None | str | Unset = UNSET,
) -> Response[AgentExecutionDurationSummaryResponseSchema | Any]:
    """Get Agent Execution Duration Summary

     Get execution duration statistics and a per-user breakdown for an agent.

    `overall` aggregates average/min/max duration (in seconds) across every execution
    of this agent that reached a terminal state with a recorded duration;
    PENDING/STARTED runs are excluded from both `count` and the average, since neither
    has a meaningful duration yet. `by_user` breaks the same population down by the
    user who created each execution — a null `user_id` groups executions with no
    attributed creator (e.g. scheduler-triggered runs). Pair `by_user` with the
    credits-per-user breakdown from `GET /credits/usage?dimension=USER&agent_id=...`
    by matching on `user_id` to build a combined per-user usage table (owner/admin
    only, as that endpoint is); this endpoint carries no user identity of its own.
    Optionally narrowed to `daterange`. An owner or admin sees every execution of
    the agent; a member sees only the executions they created, so `by_user` holds
    at most their own row.

    Args:
        agent_id (int):
        daterange (None | str | Unset): Date range as 'start,end' (ISO 8601 dates). Either part
            can be omitted, e.g. '2024-01-01,2024-12-31', '2024-01-01,' or ',2024-12-31'. A single
            date without a comma (e.g. '2024-01-01') is also accepted and sets date_from with an open-
            ended date_to.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgentExecutionDurationSummaryResponseSchema | Any]
    """

    kwargs = _get_kwargs(
        agent_id=agent_id,
        daterange=daterange,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    agent_id: int,
    *,
    client: AuthenticatedClient,
    daterange: None | str | Unset = UNSET,
) -> AgentExecutionDurationSummaryResponseSchema | Any | None:
    """Get Agent Execution Duration Summary

     Get execution duration statistics and a per-user breakdown for an agent.

    `overall` aggregates average/min/max duration (in seconds) across every execution
    of this agent that reached a terminal state with a recorded duration;
    PENDING/STARTED runs are excluded from both `count` and the average, since neither
    has a meaningful duration yet. `by_user` breaks the same population down by the
    user who created each execution — a null `user_id` groups executions with no
    attributed creator (e.g. scheduler-triggered runs). Pair `by_user` with the
    credits-per-user breakdown from `GET /credits/usage?dimension=USER&agent_id=...`
    by matching on `user_id` to build a combined per-user usage table (owner/admin
    only, as that endpoint is); this endpoint carries no user identity of its own.
    Optionally narrowed to `daterange`. An owner or admin sees every execution of
    the agent; a member sees only the executions they created, so `by_user` holds
    at most their own row.

    Args:
        agent_id (int):
        daterange (None | str | Unset): Date range as 'start,end' (ISO 8601 dates). Either part
            can be omitted, e.g. '2024-01-01,2024-12-31', '2024-01-01,' or ',2024-12-31'. A single
            date without a comma (e.g. '2024-01-01') is also accepted and sets date_from with an open-
            ended date_to.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgentExecutionDurationSummaryResponseSchema | Any
    """

    return (
        await asyncio_detailed(
            agent_id=agent_id,
            client=client,
            daterange=daterange,
        )
    ).parsed
