from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.execution_status_distribution_response_schema import (
    ExecutionStatusDistributionResponseSchema,
)
from ...models.usage_grouping import UsageGrouping
from ...types import UNSET, Response, Unset


def _get_kwargs(
    agent_id: int,
    *,
    organisation_id: int | None | Unset = UNSET,
    group: None | Unset | UsageGrouping = UNSET,
    daterange: None | str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_organisation_id: int | None | Unset
    if isinstance(organisation_id, Unset):
        json_organisation_id = UNSET
    else:
        json_organisation_id = organisation_id
    params["organisation_id"] = json_organisation_id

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
        "url": "/api/v1/agents/{agent_id}/status".format(
            agent_id=quote(str(agent_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | ExecutionStatusDistributionResponseSchema | None:
    if response.status_code == 200:
        response_200 = ExecutionStatusDistributionResponseSchema.from_dict(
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
) -> Response[Any | ExecutionStatusDistributionResponseSchema]:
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
    organisation_id: int | None | Unset = UNSET,
    group: None | Unset | UsageGrouping = UNSET,
    daterange: None | str | Unset = UNSET,
) -> Response[Any | ExecutionStatusDistributionResponseSchema]:
    """Get Agent Status Distribution

     Get execution status distribution for an agent grouped by time period.

    Returns per-period counts of executions in each status (PENDING, STARTED,
    SUCCESS, FAILURE, CANCELED). Groups results by DAY (default), MONTH, YEAR,
    or TOTAL (single aggregated row with period='total').
    Accessible by any member of the agent's organisation. Superusers may query
    agents in any organisation by providing the ``organisation_id`` parameter.

    Args:
        agent_id (int):
        organisation_id (int | None | Unset): Organisation ID. Defaults to the caller's own
            organisation. Superusers may specify any organisation.
        group (None | Unset | UsageGrouping): Time grouping granularity (DAY, MONTH, YEAR, or
            TOTAL). Defaults to DAY if omitted. TOTAL collapses all results into a single row with
            period='total'.
        daterange (None | str | Unset): Date range as 'start,end' (ISO 8601 dates). Either part
            can be omitted, e.g. '2024-01-01,2024-12-31', '2024-01-01,' or ',2024-12-31'. A single
            date without a comma (e.g. '2024-01-01') is also accepted and sets date_from with an open-
            ended date_to.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ExecutionStatusDistributionResponseSchema]
    """

    kwargs = _get_kwargs(
        agent_id=agent_id,
        organisation_id=organisation_id,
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
    organisation_id: int | None | Unset = UNSET,
    group: None | Unset | UsageGrouping = UNSET,
    daterange: None | str | Unset = UNSET,
) -> Any | ExecutionStatusDistributionResponseSchema | None:
    """Get Agent Status Distribution

     Get execution status distribution for an agent grouped by time period.

    Returns per-period counts of executions in each status (PENDING, STARTED,
    SUCCESS, FAILURE, CANCELED). Groups results by DAY (default), MONTH, YEAR,
    or TOTAL (single aggregated row with period='total').
    Accessible by any member of the agent's organisation. Superusers may query
    agents in any organisation by providing the ``organisation_id`` parameter.

    Args:
        agent_id (int):
        organisation_id (int | None | Unset): Organisation ID. Defaults to the caller's own
            organisation. Superusers may specify any organisation.
        group (None | Unset | UsageGrouping): Time grouping granularity (DAY, MONTH, YEAR, or
            TOTAL). Defaults to DAY if omitted. TOTAL collapses all results into a single row with
            period='total'.
        daterange (None | str | Unset): Date range as 'start,end' (ISO 8601 dates). Either part
            can be omitted, e.g. '2024-01-01,2024-12-31', '2024-01-01,' or ',2024-12-31'. A single
            date without a comma (e.g. '2024-01-01') is also accepted and sets date_from with an open-
            ended date_to.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ExecutionStatusDistributionResponseSchema
    """

    return sync_detailed(
        agent_id=agent_id,
        client=client,
        organisation_id=organisation_id,
        group=group,
        daterange=daterange,
    ).parsed


async def asyncio_detailed(
    agent_id: int,
    *,
    client: AuthenticatedClient,
    organisation_id: int | None | Unset = UNSET,
    group: None | Unset | UsageGrouping = UNSET,
    daterange: None | str | Unset = UNSET,
) -> Response[Any | ExecutionStatusDistributionResponseSchema]:
    """Get Agent Status Distribution

     Get execution status distribution for an agent grouped by time period.

    Returns per-period counts of executions in each status (PENDING, STARTED,
    SUCCESS, FAILURE, CANCELED). Groups results by DAY (default), MONTH, YEAR,
    or TOTAL (single aggregated row with period='total').
    Accessible by any member of the agent's organisation. Superusers may query
    agents in any organisation by providing the ``organisation_id`` parameter.

    Args:
        agent_id (int):
        organisation_id (int | None | Unset): Organisation ID. Defaults to the caller's own
            organisation. Superusers may specify any organisation.
        group (None | Unset | UsageGrouping): Time grouping granularity (DAY, MONTH, YEAR, or
            TOTAL). Defaults to DAY if omitted. TOTAL collapses all results into a single row with
            period='total'.
        daterange (None | str | Unset): Date range as 'start,end' (ISO 8601 dates). Either part
            can be omitted, e.g. '2024-01-01,2024-12-31', '2024-01-01,' or ',2024-12-31'. A single
            date without a comma (e.g. '2024-01-01') is also accepted and sets date_from with an open-
            ended date_to.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ExecutionStatusDistributionResponseSchema]
    """

    kwargs = _get_kwargs(
        agent_id=agent_id,
        organisation_id=organisation_id,
        group=group,
        daterange=daterange,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    agent_id: int,
    *,
    client: AuthenticatedClient,
    organisation_id: int | None | Unset = UNSET,
    group: None | Unset | UsageGrouping = UNSET,
    daterange: None | str | Unset = UNSET,
) -> Any | ExecutionStatusDistributionResponseSchema | None:
    """Get Agent Status Distribution

     Get execution status distribution for an agent grouped by time period.

    Returns per-period counts of executions in each status (PENDING, STARTED,
    SUCCESS, FAILURE, CANCELED). Groups results by DAY (default), MONTH, YEAR,
    or TOTAL (single aggregated row with period='total').
    Accessible by any member of the agent's organisation. Superusers may query
    agents in any organisation by providing the ``organisation_id`` parameter.

    Args:
        agent_id (int):
        organisation_id (int | None | Unset): Organisation ID. Defaults to the caller's own
            organisation. Superusers may specify any organisation.
        group (None | Unset | UsageGrouping): Time grouping granularity (DAY, MONTH, YEAR, or
            TOTAL). Defaults to DAY if omitted. TOTAL collapses all results into a single row with
            period='total'.
        daterange (None | str | Unset): Date range as 'start,end' (ISO 8601 dates). Either part
            can be omitted, e.g. '2024-01-01,2024-12-31', '2024-01-01,' or ',2024-12-31'. A single
            date without a comma (e.g. '2024-01-01') is also accepted and sets date_from with an open-
            ended date_to.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ExecutionStatusDistributionResponseSchema
    """

    return (
        await asyncio_detailed(
            agent_id=agent_id,
            client=client,
            organisation_id=organisation_id,
            group=group,
            daterange=daterange,
        )
    ).parsed
