from http import HTTPStatus
from typing import Any, cast

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.report_list_response_schema import ReportListResponseSchema
from ...models.report_status import ReportStatus
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    skip: int | Unset = 0,
    limit: int | Unset = 25,
    daterange: None | str | Unset = UNSET,
    search: None | str | Unset = UNSET,
    agent_id: int | None | Unset = UNSET,
    status: None | ReportStatus | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["skip"] = skip

    params["limit"] = limit

    json_daterange: None | str | Unset
    if isinstance(daterange, Unset):
        json_daterange = UNSET
    else:
        json_daterange = daterange
    params["daterange"] = json_daterange

    json_search: None | str | Unset
    if isinstance(search, Unset):
        json_search = UNSET
    else:
        json_search = search
    params["search"] = json_search

    json_agent_id: int | None | Unset
    if isinstance(agent_id, Unset):
        json_agent_id = UNSET
    else:
        json_agent_id = agent_id
    params["agent_id"] = json_agent_id

    json_status: None | str | Unset
    if isinstance(status, Unset):
        json_status = UNSET
    elif isinstance(status, ReportStatus):
        json_status = status.value
    else:
        json_status = status
    params["status"] = json_status

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/reports/",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | ReportListResponseSchema | None:
    if response.status_code == 200:
        response_200 = ReportListResponseSchema.from_dict(response.json())

        return response_200

    if response.status_code == 401:
        response_401 = cast(Any, None)
        return response_401

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Any | ReportListResponseSchema]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    skip: int | Unset = 0,
    limit: int | Unset = 25,
    daterange: None | str | Unset = UNSET,
    search: None | str | Unset = UNSET,
    agent_id: int | None | Unset = UNSET,
    status: None | ReportStatus | Unset = UNSET,
) -> Response[Any | ReportListResponseSchema]:
    """List Reports

     List reports in the caller's organisation, optionally filtered.

    Supports pagination via `skip` and `limit`, and filtering by `search`,
    `agent_id`, `status`, and `daterange`. Filters compose: when multiple are
    supplied, the result set is the intersection.

    Args:
        skip (int | Unset): Number of items to skip Default: 0.
        limit (int | Unset): Maximum number of items to return Default: 25.
        daterange (None | str | Unset): Date range as 'start,end' (ISO 8601 dates). Either part
            can be omitted, e.g. '2024-01-01,2024-12-31', '2024-01-01,' or ',2024-12-31'. A single
            date without a comma (e.g. '2024-01-01') is also accepted and sets date_from with an open-
            ended date_to.
        search (None | str | Unset): Case-insensitive substring match on title.
        agent_id (int | None | Unset): Filter by agent ID.
        status (None | ReportStatus | Unset): Filter by status.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ReportListResponseSchema]
    """

    kwargs = _get_kwargs(
        skip=skip,
        limit=limit,
        daterange=daterange,
        search=search,
        agent_id=agent_id,
        status=status,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    skip: int | Unset = 0,
    limit: int | Unset = 25,
    daterange: None | str | Unset = UNSET,
    search: None | str | Unset = UNSET,
    agent_id: int | None | Unset = UNSET,
    status: None | ReportStatus | Unset = UNSET,
) -> Any | ReportListResponseSchema | None:
    """List Reports

     List reports in the caller's organisation, optionally filtered.

    Supports pagination via `skip` and `limit`, and filtering by `search`,
    `agent_id`, `status`, and `daterange`. Filters compose: when multiple are
    supplied, the result set is the intersection.

    Args:
        skip (int | Unset): Number of items to skip Default: 0.
        limit (int | Unset): Maximum number of items to return Default: 25.
        daterange (None | str | Unset): Date range as 'start,end' (ISO 8601 dates). Either part
            can be omitted, e.g. '2024-01-01,2024-12-31', '2024-01-01,' or ',2024-12-31'. A single
            date without a comma (e.g. '2024-01-01') is also accepted and sets date_from with an open-
            ended date_to.
        search (None | str | Unset): Case-insensitive substring match on title.
        agent_id (int | None | Unset): Filter by agent ID.
        status (None | ReportStatus | Unset): Filter by status.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ReportListResponseSchema
    """

    return sync_detailed(
        client=client,
        skip=skip,
        limit=limit,
        daterange=daterange,
        search=search,
        agent_id=agent_id,
        status=status,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    skip: int | Unset = 0,
    limit: int | Unset = 25,
    daterange: None | str | Unset = UNSET,
    search: None | str | Unset = UNSET,
    agent_id: int | None | Unset = UNSET,
    status: None | ReportStatus | Unset = UNSET,
) -> Response[Any | ReportListResponseSchema]:
    """List Reports

     List reports in the caller's organisation, optionally filtered.

    Supports pagination via `skip` and `limit`, and filtering by `search`,
    `agent_id`, `status`, and `daterange`. Filters compose: when multiple are
    supplied, the result set is the intersection.

    Args:
        skip (int | Unset): Number of items to skip Default: 0.
        limit (int | Unset): Maximum number of items to return Default: 25.
        daterange (None | str | Unset): Date range as 'start,end' (ISO 8601 dates). Either part
            can be omitted, e.g. '2024-01-01,2024-12-31', '2024-01-01,' or ',2024-12-31'. A single
            date without a comma (e.g. '2024-01-01') is also accepted and sets date_from with an open-
            ended date_to.
        search (None | str | Unset): Case-insensitive substring match on title.
        agent_id (int | None | Unset): Filter by agent ID.
        status (None | ReportStatus | Unset): Filter by status.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ReportListResponseSchema]
    """

    kwargs = _get_kwargs(
        skip=skip,
        limit=limit,
        daterange=daterange,
        search=search,
        agent_id=agent_id,
        status=status,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    skip: int | Unset = 0,
    limit: int | Unset = 25,
    daterange: None | str | Unset = UNSET,
    search: None | str | Unset = UNSET,
    agent_id: int | None | Unset = UNSET,
    status: None | ReportStatus | Unset = UNSET,
) -> Any | ReportListResponseSchema | None:
    """List Reports

     List reports in the caller's organisation, optionally filtered.

    Supports pagination via `skip` and `limit`, and filtering by `search`,
    `agent_id`, `status`, and `daterange`. Filters compose: when multiple are
    supplied, the result set is the intersection.

    Args:
        skip (int | Unset): Number of items to skip Default: 0.
        limit (int | Unset): Maximum number of items to return Default: 25.
        daterange (None | str | Unset): Date range as 'start,end' (ISO 8601 dates). Either part
            can be omitted, e.g. '2024-01-01,2024-12-31', '2024-01-01,' or ',2024-12-31'. A single
            date without a comma (e.g. '2024-01-01') is also accepted and sets date_from with an open-
            ended date_to.
        search (None | str | Unset): Case-insensitive substring match on title.
        agent_id (int | None | Unset): Filter by agent ID.
        status (None | ReportStatus | Unset): Filter by status.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ReportListResponseSchema
    """

    return (
        await asyncio_detailed(
            client=client,
            skip=skip,
            limit=limit,
            daterange=daterange,
            search=search,
            agent_id=agent_id,
            status=status,
        )
    ).parsed
