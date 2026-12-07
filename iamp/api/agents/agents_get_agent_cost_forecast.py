from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.agent_cost_forecast_response_schema import (
    AgentCostForecastResponseSchema,
)
from ...models.forecast_method import ForecastMethod
from ...types import UNSET, Response, Unset


def _get_kwargs(
    agent_id: int,
    *,
    method: ForecastMethod | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_method: str | Unset = UNSET
    if not isinstance(method, Unset):
        json_method = method.value

    params["method"] = json_method

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/agents/{agent_id}/usage/forecast".format(
            agent_id=quote(str(agent_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> AgentCostForecastResponseSchema | Any | None:
    if response.status_code == 200:
        response_200 = AgentCostForecastResponseSchema.from_dict(response.json())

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
) -> Response[AgentCostForecastResponseSchema | Any]:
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
    method: ForecastMethod | Unset = UNSET,
) -> Response[AgentCostForecastResponseSchema | Any]:
    """Get Agent Cost Forecast

     Get a cost and credits forecast for an agent through the end of the current month.

    Returns actual cumulative cost (`items`) and credits (`credits`) for each day from the
    start of the current month to yesterday, followed by projected cumulative values from
    today onwards. `items` may have multiple rows per date (one per currency); `credits` has
    at most one row per date, since credits carry no currency dimension.
    Requires platform administration role (admin or owner).

    Args:
        agent_id (int):
        method (ForecastMethod | Unset): Algorithm used to project future costs in a cost
            forecast.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgentCostForecastResponseSchema | Any]
    """

    kwargs = _get_kwargs(
        agent_id=agent_id,
        method=method,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    agent_id: int,
    *,
    client: AuthenticatedClient,
    method: ForecastMethod | Unset = UNSET,
) -> AgentCostForecastResponseSchema | Any | None:
    """Get Agent Cost Forecast

     Get a cost and credits forecast for an agent through the end of the current month.

    Returns actual cumulative cost (`items`) and credits (`credits`) for each day from the
    start of the current month to yesterday, followed by projected cumulative values from
    today onwards. `items` may have multiple rows per date (one per currency); `credits` has
    at most one row per date, since credits carry no currency dimension.
    Requires platform administration role (admin or owner).

    Args:
        agent_id (int):
        method (ForecastMethod | Unset): Algorithm used to project future costs in a cost
            forecast.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgentCostForecastResponseSchema | Any
    """

    return sync_detailed(
        agent_id=agent_id,
        client=client,
        method=method,
    ).parsed


async def asyncio_detailed(
    agent_id: int,
    *,
    client: AuthenticatedClient,
    method: ForecastMethod | Unset = UNSET,
) -> Response[AgentCostForecastResponseSchema | Any]:
    """Get Agent Cost Forecast

     Get a cost and credits forecast for an agent through the end of the current month.

    Returns actual cumulative cost (`items`) and credits (`credits`) for each day from the
    start of the current month to yesterday, followed by projected cumulative values from
    today onwards. `items` may have multiple rows per date (one per currency); `credits` has
    at most one row per date, since credits carry no currency dimension.
    Requires platform administration role (admin or owner).

    Args:
        agent_id (int):
        method (ForecastMethod | Unset): Algorithm used to project future costs in a cost
            forecast.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgentCostForecastResponseSchema | Any]
    """

    kwargs = _get_kwargs(
        agent_id=agent_id,
        method=method,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    agent_id: int,
    *,
    client: AuthenticatedClient,
    method: ForecastMethod | Unset = UNSET,
) -> AgentCostForecastResponseSchema | Any | None:
    """Get Agent Cost Forecast

     Get a cost and credits forecast for an agent through the end of the current month.

    Returns actual cumulative cost (`items`) and credits (`credits`) for each day from the
    start of the current month to yesterday, followed by projected cumulative values from
    today onwards. `items` may have multiple rows per date (one per currency); `credits` has
    at most one row per date, since credits carry no currency dimension.
    Requires platform administration role (admin or owner).

    Args:
        agent_id (int):
        method (ForecastMethod | Unset): Algorithm used to project future costs in a cost
            forecast.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgentCostForecastResponseSchema | Any
    """

    return (
        await asyncio_detailed(
            agent_id=agent_id,
            client=client,
            method=method,
        )
    ).parsed
