from http import HTTPStatus
from typing import Any, cast
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.agent_list_response_schema import AgentListResponseSchema
from ...models.list_agents_status_type_0 import ListAgentsStatusType0
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    skip: int | Unset = 0,
    limit: int | Unset = 25,
    search: None | str | Unset = UNSET,
    status: ListAgentsStatusType0 | None | Unset = UNSET,
    created_by: list[UUID] | None | Unset = UNSET,
    is_bookmarked: bool | None | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["skip"] = skip

    params["limit"] = limit

    json_search: None | str | Unset
    if isinstance(search, Unset):
        json_search = UNSET
    else:
        json_search = search
    params["search"] = json_search

    json_status: None | str | Unset
    if isinstance(status, Unset):
        json_status = UNSET
    elif isinstance(status, ListAgentsStatusType0):
        json_status = status.value
    else:
        json_status = status
    params["status"] = json_status

    json_created_by: list[str] | None | Unset
    if isinstance(created_by, Unset):
        json_created_by = UNSET
    elif isinstance(created_by, list):
        json_created_by = []
        for created_by_type_0_item_data in created_by:
            created_by_type_0_item = str(created_by_type_0_item_data)
            json_created_by.append(created_by_type_0_item)

    else:
        json_created_by = created_by
    params["created_by"] = json_created_by

    json_is_bookmarked: bool | None | Unset
    if isinstance(is_bookmarked, Unset):
        json_is_bookmarked = UNSET
    else:
        json_is_bookmarked = is_bookmarked
    params["is_bookmarked"] = json_is_bookmarked

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/agents/",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> AgentListResponseSchema | Any | None:
    if response.status_code == 200:
        response_200 = AgentListResponseSchema.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 401:
        response_401 = cast(Any, None)
        return response_401

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[AgentListResponseSchema | Any]:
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
    search: None | str | Unset = UNSET,
    status: ListAgentsStatusType0 | None | Unset = UNSET,
    created_by: list[UUID] | None | Unset = UNSET,
    is_bookmarked: bool | None | Unset = UNSET,
) -> Response[AgentListResponseSchema | Any]:
    """List agents

     List agents.

    Users can only access agents within their organisation.
    Returns a paginated list of agents. The agents the current user bookmarked
    come first, sorted alphabetically by name, followed by the other agents,
    newest first.
    Optionally filter by name using the ``search`` query parameter, by
    status (enabled/disabled) using the ``status`` query parameter, by owner
    using the ``created_by`` query parameter (repeat it to match any of several
    users) and by the current user's bookmarks using the ``is_bookmarked`` query
    parameter. Filters combine with AND.

    Args:
        skip (int | Unset): Number of items to skip Default: 0.
        limit (int | Unset): Maximum number of items to return Default: 25.
        search (None | str | Unset): Search agents by name (case-insensitive substring match).
            Must be 3–128 characters.
        status (ListAgentsStatusType0 | None | Unset): Filter agents by status (`enabled` or
            `disabled`).
        created_by (list[UUID] | None | Unset): Filter agents by the ID of the user who owns them
            (repeat the parameter for multiple)
        is_bookmarked (bool | None | Unset): Filter agents by whether the current user bookmarked
            them (optional).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgentListResponseSchema | Any]
    """

    kwargs = _get_kwargs(
        skip=skip,
        limit=limit,
        search=search,
        status=status,
        created_by=created_by,
        is_bookmarked=is_bookmarked,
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
    search: None | str | Unset = UNSET,
    status: ListAgentsStatusType0 | None | Unset = UNSET,
    created_by: list[UUID] | None | Unset = UNSET,
    is_bookmarked: bool | None | Unset = UNSET,
) -> AgentListResponseSchema | Any | None:
    """List agents

     List agents.

    Users can only access agents within their organisation.
    Returns a paginated list of agents. The agents the current user bookmarked
    come first, sorted alphabetically by name, followed by the other agents,
    newest first.
    Optionally filter by name using the ``search`` query parameter, by
    status (enabled/disabled) using the ``status`` query parameter, by owner
    using the ``created_by`` query parameter (repeat it to match any of several
    users) and by the current user's bookmarks using the ``is_bookmarked`` query
    parameter. Filters combine with AND.

    Args:
        skip (int | Unset): Number of items to skip Default: 0.
        limit (int | Unset): Maximum number of items to return Default: 25.
        search (None | str | Unset): Search agents by name (case-insensitive substring match).
            Must be 3–128 characters.
        status (ListAgentsStatusType0 | None | Unset): Filter agents by status (`enabled` or
            `disabled`).
        created_by (list[UUID] | None | Unset): Filter agents by the ID of the user who owns them
            (repeat the parameter for multiple)
        is_bookmarked (bool | None | Unset): Filter agents by whether the current user bookmarked
            them (optional).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgentListResponseSchema | Any
    """

    return sync_detailed(
        client=client,
        skip=skip,
        limit=limit,
        search=search,
        status=status,
        created_by=created_by,
        is_bookmarked=is_bookmarked,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    skip: int | Unset = 0,
    limit: int | Unset = 25,
    search: None | str | Unset = UNSET,
    status: ListAgentsStatusType0 | None | Unset = UNSET,
    created_by: list[UUID] | None | Unset = UNSET,
    is_bookmarked: bool | None | Unset = UNSET,
) -> Response[AgentListResponseSchema | Any]:
    """List agents

     List agents.

    Users can only access agents within their organisation.
    Returns a paginated list of agents. The agents the current user bookmarked
    come first, sorted alphabetically by name, followed by the other agents,
    newest first.
    Optionally filter by name using the ``search`` query parameter, by
    status (enabled/disabled) using the ``status`` query parameter, by owner
    using the ``created_by`` query parameter (repeat it to match any of several
    users) and by the current user's bookmarks using the ``is_bookmarked`` query
    parameter. Filters combine with AND.

    Args:
        skip (int | Unset): Number of items to skip Default: 0.
        limit (int | Unset): Maximum number of items to return Default: 25.
        search (None | str | Unset): Search agents by name (case-insensitive substring match).
            Must be 3–128 characters.
        status (ListAgentsStatusType0 | None | Unset): Filter agents by status (`enabled` or
            `disabled`).
        created_by (list[UUID] | None | Unset): Filter agents by the ID of the user who owns them
            (repeat the parameter for multiple)
        is_bookmarked (bool | None | Unset): Filter agents by whether the current user bookmarked
            them (optional).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgentListResponseSchema | Any]
    """

    kwargs = _get_kwargs(
        skip=skip,
        limit=limit,
        search=search,
        status=status,
        created_by=created_by,
        is_bookmarked=is_bookmarked,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    skip: int | Unset = 0,
    limit: int | Unset = 25,
    search: None | str | Unset = UNSET,
    status: ListAgentsStatusType0 | None | Unset = UNSET,
    created_by: list[UUID] | None | Unset = UNSET,
    is_bookmarked: bool | None | Unset = UNSET,
) -> AgentListResponseSchema | Any | None:
    """List agents

     List agents.

    Users can only access agents within their organisation.
    Returns a paginated list of agents. The agents the current user bookmarked
    come first, sorted alphabetically by name, followed by the other agents,
    newest first.
    Optionally filter by name using the ``search`` query parameter, by
    status (enabled/disabled) using the ``status`` query parameter, by owner
    using the ``created_by`` query parameter (repeat it to match any of several
    users) and by the current user's bookmarks using the ``is_bookmarked`` query
    parameter. Filters combine with AND.

    Args:
        skip (int | Unset): Number of items to skip Default: 0.
        limit (int | Unset): Maximum number of items to return Default: 25.
        search (None | str | Unset): Search agents by name (case-insensitive substring match).
            Must be 3–128 characters.
        status (ListAgentsStatusType0 | None | Unset): Filter agents by status (`enabled` or
            `disabled`).
        created_by (list[UUID] | None | Unset): Filter agents by the ID of the user who owns them
            (repeat the parameter for multiple)
        is_bookmarked (bool | None | Unset): Filter agents by whether the current user bookmarked
            them (optional).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgentListResponseSchema | Any
    """

    return (
        await asyncio_detailed(
            client=client,
            skip=skip,
            limit=limit,
            search=search,
            status=status,
            created_by=created_by,
            is_bookmarked=is_bookmarked,
        )
    ).parsed
