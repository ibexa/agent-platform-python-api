from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.agent_impact_metric_aggregate_response_schema import (
    AgentImpactMetricAggregateResponseSchema,
)
from ...models.usage_grouping import UsageGrouping
from ...types import UNSET, Response, Unset


def _get_kwargs(
    agent_id: int,
    *,
    group: None | Unset | UsageGrouping = UNSET,
    user_id: None | Unset | UUID = UNSET,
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

    json_user_id: None | str | Unset
    if isinstance(user_id, Unset):
        json_user_id = UNSET
    elif isinstance(user_id, UUID):
        json_user_id = str(user_id)
    else:
        json_user_id = user_id
    params["user_id"] = json_user_id

    json_daterange: None | str | Unset
    if isinstance(daterange, Unset):
        json_daterange = UNSET
    else:
        json_daterange = daterange
    params["daterange"] = json_daterange

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/agents/{agent_id}/impact-metrics".format(
            agent_id=quote(str(agent_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> AgentImpactMetricAggregateResponseSchema | Any | None:
    if response.status_code == 200:
        response_200 = AgentImpactMetricAggregateResponseSchema.from_dict(
            response.json()
        )

        return response_200

    if response.status_code == 401:
        response_401 = cast(Any, None)
        return response_401

    if response.status_code == 403:
        response_403 = cast(Any, None)
        return response_403

    if response.status_code == 404:
        response_404 = cast(Any, None)
        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[AgentImpactMetricAggregateResponseSchema | Any]:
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
    user_id: None | Unset | UUID = UNSET,
    daterange: None | str | Unset = UNSET,
) -> Response[AgentImpactMetricAggregateResponseSchema | Any]:
    """Get Agent Impact Metrics

     Get aggregated impact-metric totals (e.g. time saved, cost saved) for an agent.

    Sums the agent's per-run impact_metric_value across its successful executions,
    grouped by the requested time period, metric_type and unit (values in different
    units are never summed together). Requires platform administration role (admin or owner).

    Args:
        agent_id (int):
        group (None | Unset | UsageGrouping): Time grouping granularity. If omitted, all data is
            aggregated into a single total.
        user_id (None | Unset | UUID): Restrict to executions triggered by this user. Defaults to
            all users in the organisation.
        daterange (None | str | Unset): Date range as 'start,end' (ISO 8601 dates). Either part
            can be omitted, e.g. '2024-01-01,2024-12-31', '2024-01-01,' or ',2024-12-31'. A single
            date without a comma (e.g. '2024-01-01') is also accepted and sets date_from with an open-
            ended date_to.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgentImpactMetricAggregateResponseSchema | Any]
    """

    kwargs = _get_kwargs(
        agent_id=agent_id,
        group=group,
        user_id=user_id,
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
    user_id: None | Unset | UUID = UNSET,
    daterange: None | str | Unset = UNSET,
) -> AgentImpactMetricAggregateResponseSchema | Any | None:
    """Get Agent Impact Metrics

     Get aggregated impact-metric totals (e.g. time saved, cost saved) for an agent.

    Sums the agent's per-run impact_metric_value across its successful executions,
    grouped by the requested time period, metric_type and unit (values in different
    units are never summed together). Requires platform administration role (admin or owner).

    Args:
        agent_id (int):
        group (None | Unset | UsageGrouping): Time grouping granularity. If omitted, all data is
            aggregated into a single total.
        user_id (None | Unset | UUID): Restrict to executions triggered by this user. Defaults to
            all users in the organisation.
        daterange (None | str | Unset): Date range as 'start,end' (ISO 8601 dates). Either part
            can be omitted, e.g. '2024-01-01,2024-12-31', '2024-01-01,' or ',2024-12-31'. A single
            date without a comma (e.g. '2024-01-01') is also accepted and sets date_from with an open-
            ended date_to.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgentImpactMetricAggregateResponseSchema | Any
    """

    return sync_detailed(
        agent_id=agent_id,
        client=client,
        group=group,
        user_id=user_id,
        daterange=daterange,
    ).parsed


async def asyncio_detailed(
    agent_id: int,
    *,
    client: AuthenticatedClient,
    group: None | Unset | UsageGrouping = UNSET,
    user_id: None | Unset | UUID = UNSET,
    daterange: None | str | Unset = UNSET,
) -> Response[AgentImpactMetricAggregateResponseSchema | Any]:
    """Get Agent Impact Metrics

     Get aggregated impact-metric totals (e.g. time saved, cost saved) for an agent.

    Sums the agent's per-run impact_metric_value across its successful executions,
    grouped by the requested time period, metric_type and unit (values in different
    units are never summed together). Requires platform administration role (admin or owner).

    Args:
        agent_id (int):
        group (None | Unset | UsageGrouping): Time grouping granularity. If omitted, all data is
            aggregated into a single total.
        user_id (None | Unset | UUID): Restrict to executions triggered by this user. Defaults to
            all users in the organisation.
        daterange (None | str | Unset): Date range as 'start,end' (ISO 8601 dates). Either part
            can be omitted, e.g. '2024-01-01,2024-12-31', '2024-01-01,' or ',2024-12-31'. A single
            date without a comma (e.g. '2024-01-01') is also accepted and sets date_from with an open-
            ended date_to.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgentImpactMetricAggregateResponseSchema | Any]
    """

    kwargs = _get_kwargs(
        agent_id=agent_id,
        group=group,
        user_id=user_id,
        daterange=daterange,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    agent_id: int,
    *,
    client: AuthenticatedClient,
    group: None | Unset | UsageGrouping = UNSET,
    user_id: None | Unset | UUID = UNSET,
    daterange: None | str | Unset = UNSET,
) -> AgentImpactMetricAggregateResponseSchema | Any | None:
    """Get Agent Impact Metrics

     Get aggregated impact-metric totals (e.g. time saved, cost saved) for an agent.

    Sums the agent's per-run impact_metric_value across its successful executions,
    grouped by the requested time period, metric_type and unit (values in different
    units are never summed together). Requires platform administration role (admin or owner).

    Args:
        agent_id (int):
        group (None | Unset | UsageGrouping): Time grouping granularity. If omitted, all data is
            aggregated into a single total.
        user_id (None | Unset | UUID): Restrict to executions triggered by this user. Defaults to
            all users in the organisation.
        daterange (None | str | Unset): Date range as 'start,end' (ISO 8601 dates). Either part
            can be omitted, e.g. '2024-01-01,2024-12-31', '2024-01-01,' or ',2024-12-31'. A single
            date without a comma (e.g. '2024-01-01') is also accepted and sets date_from with an open-
            ended date_to.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgentImpactMetricAggregateResponseSchema | Any
    """

    return (
        await asyncio_detailed(
            agent_id=agent_id,
            client=client,
            group=group,
            user_id=user_id,
            daterange=daterange,
        )
    ).parsed
