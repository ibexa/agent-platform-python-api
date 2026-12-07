from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.agent_usage_aggregate_response_schema import (
    AgentUsageAggregateResponseSchema,
)
from ...models.usage_grouping import UsageGrouping
from ...types import UNSET, Response, Unset


def _get_kwargs(
    agent_id: int,
    *,
    group: None | Unset | UsageGrouping = UNSET,
    daterange: None | str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_group: None | str | Unset
    if isinstance(group, Unset):
        json_group = UNSET
    elif isinstance(group, UsageGrouping):
        json_group = group.value
    else:
        json_group = group
    params["group"] = json_group

    json_daterange: None | str | Unset
    if isinstance(daterange, Unset):
        json_daterange = UNSET
    else:
        json_daterange = daterange
    params["daterange"] = json_daterange

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/agents/{agent_id}/usage".format(
            agent_id=quote(str(agent_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> AgentUsageAggregateResponseSchema | Any | None:
    if response.status_code == 200:
        response_200 = AgentUsageAggregateResponseSchema.from_dict(response.json())

        return response_200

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
) -> Response[AgentUsageAggregateResponseSchema | Any]:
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
    group: None | Unset | UsageGrouping = UNSET,
    daterange: None | str | Unset = UNSET,
) -> Response[AgentUsageAggregateResponseSchema | Any]:
    """Get Agent Usage

     Get aggregated execution cost, token, and credit usage for an agent.

    Groups results by the requested time period (day, month, or year). Returns
    token/cost usage (`items`) and AGENT_EXECUTION credit spend (`credits`) as
    parallel lists matched by `period` — not merged into one row, since `items`
    may have multiple rows per period (one per currency) while credits carry no
    currency dimension. Each `credits` entry also splits out
    `execution_credits_spent`/`conversation_credits_spent`, which are
    independent, possibly-overlapping sums rather than a partition of the total.
    If no grouping is specified, all data is aggregated into a single total row.
    An owner or admin sees the whole organisation's usage of the agent. A member
    sees only their own `items`, and their own `credits` on an agent with an
    unlimited budget but the whole organisation's `credits` on a limited one.

    Args:
        agent_id (int):
        group (None | Unset | UsageGrouping): Time grouping granularity. If omitted, all data is
            aggregated into a single total.
        daterange (None | str | Unset): Date range as 'start,end' (ISO 8601 dates). Either part
            can be omitted, e.g. '2024-01-01,2024-12-31', '2024-01-01,' or ',2024-12-31'. A single
            date without a comma (e.g. '2024-01-01') is also accepted and sets date_from with an open-
            ended date_to.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgentUsageAggregateResponseSchema | Any]
    """

    kwargs = _get_kwargs(
        agent_id=agent_id,
        group=group,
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
    group: None | Unset | UsageGrouping = UNSET,
    daterange: None | str | Unset = UNSET,
) -> AgentUsageAggregateResponseSchema | Any | None:
    """Get Agent Usage

     Get aggregated execution cost, token, and credit usage for an agent.

    Groups results by the requested time period (day, month, or year). Returns
    token/cost usage (`items`) and AGENT_EXECUTION credit spend (`credits`) as
    parallel lists matched by `period` — not merged into one row, since `items`
    may have multiple rows per period (one per currency) while credits carry no
    currency dimension. Each `credits` entry also splits out
    `execution_credits_spent`/`conversation_credits_spent`, which are
    independent, possibly-overlapping sums rather than a partition of the total.
    If no grouping is specified, all data is aggregated into a single total row.
    An owner or admin sees the whole organisation's usage of the agent. A member
    sees only their own `items`, and their own `credits` on an agent with an
    unlimited budget but the whole organisation's `credits` on a limited one.

    Args:
        agent_id (int):
        group (None | Unset | UsageGrouping): Time grouping granularity. If omitted, all data is
            aggregated into a single total.
        daterange (None | str | Unset): Date range as 'start,end' (ISO 8601 dates). Either part
            can be omitted, e.g. '2024-01-01,2024-12-31', '2024-01-01,' or ',2024-12-31'. A single
            date without a comma (e.g. '2024-01-01') is also accepted and sets date_from with an open-
            ended date_to.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgentUsageAggregateResponseSchema | Any
    """

    return sync_detailed(
        agent_id=agent_id,
        client=client,
        group=group,
        daterange=daterange,
    ).parsed


async def asyncio_detailed(
    agent_id: int,
    *,
    client: AuthenticatedClient,
    group: None | Unset | UsageGrouping = UNSET,
    daterange: None | str | Unset = UNSET,
) -> Response[AgentUsageAggregateResponseSchema | Any]:
    """Get Agent Usage

     Get aggregated execution cost, token, and credit usage for an agent.

    Groups results by the requested time period (day, month, or year). Returns
    token/cost usage (`items`) and AGENT_EXECUTION credit spend (`credits`) as
    parallel lists matched by `period` — not merged into one row, since `items`
    may have multiple rows per period (one per currency) while credits carry no
    currency dimension. Each `credits` entry also splits out
    `execution_credits_spent`/`conversation_credits_spent`, which are
    independent, possibly-overlapping sums rather than a partition of the total.
    If no grouping is specified, all data is aggregated into a single total row.
    An owner or admin sees the whole organisation's usage of the agent. A member
    sees only their own `items`, and their own `credits` on an agent with an
    unlimited budget but the whole organisation's `credits` on a limited one.

    Args:
        agent_id (int):
        group (None | Unset | UsageGrouping): Time grouping granularity. If omitted, all data is
            aggregated into a single total.
        daterange (None | str | Unset): Date range as 'start,end' (ISO 8601 dates). Either part
            can be omitted, e.g. '2024-01-01,2024-12-31', '2024-01-01,' or ',2024-12-31'. A single
            date without a comma (e.g. '2024-01-01') is also accepted and sets date_from with an open-
            ended date_to.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgentUsageAggregateResponseSchema | Any]
    """

    kwargs = _get_kwargs(
        agent_id=agent_id,
        group=group,
        daterange=daterange,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    agent_id: int,
    *,
    client: AuthenticatedClient,
    group: None | Unset | UsageGrouping = UNSET,
    daterange: None | str | Unset = UNSET,
) -> AgentUsageAggregateResponseSchema | Any | None:
    """Get Agent Usage

     Get aggregated execution cost, token, and credit usage for an agent.

    Groups results by the requested time period (day, month, or year). Returns
    token/cost usage (`items`) and AGENT_EXECUTION credit spend (`credits`) as
    parallel lists matched by `period` — not merged into one row, since `items`
    may have multiple rows per period (one per currency) while credits carry no
    currency dimension. Each `credits` entry also splits out
    `execution_credits_spent`/`conversation_credits_spent`, which are
    independent, possibly-overlapping sums rather than a partition of the total.
    If no grouping is specified, all data is aggregated into a single total row.
    An owner or admin sees the whole organisation's usage of the agent. A member
    sees only their own `items`, and their own `credits` on an agent with an
    unlimited budget but the whole organisation's `credits` on a limited one.

    Args:
        agent_id (int):
        group (None | Unset | UsageGrouping): Time grouping granularity. If omitted, all data is
            aggregated into a single total.
        daterange (None | str | Unset): Date range as 'start,end' (ISO 8601 dates). Either part
            can be omitted, e.g. '2024-01-01,2024-12-31', '2024-01-01,' or ',2024-12-31'. A single
            date without a comma (e.g. '2024-01-01') is also accepted and sets date_from with an open-
            ended date_to.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgentUsageAggregateResponseSchema | Any
    """

    return (
        await asyncio_detailed(
            agent_id=agent_id,
            client=client,
            group=group,
            daterange=daterange,
        )
    ).parsed
