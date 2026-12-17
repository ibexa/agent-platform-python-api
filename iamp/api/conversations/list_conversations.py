from http import HTTPStatus
from typing import Any, cast

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.conversation_list_response_schema import ConversationListResponseSchema
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    skip: int | Unset = 0,
    limit: int | Unset = 25,
    agent: int | None | Unset = UNSET,
    search: None | str | Unset = UNSET,
    is_bookmarked: bool | None | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["skip"] = skip

    params["limit"] = limit

    json_agent: int | None | Unset
    if isinstance(agent, Unset):
        json_agent = UNSET
    else:
        json_agent = agent
    params["agent"] = json_agent

    json_search: None | str | Unset
    if isinstance(search, Unset):
        json_search = UNSET
    else:
        json_search = search
    params["search"] = json_search

    json_is_bookmarked: bool | None | Unset
    if isinstance(is_bookmarked, Unset):
        json_is_bookmarked = UNSET
    else:
        json_is_bookmarked = is_bookmarked
    params["is_bookmarked"] = json_is_bookmarked

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/conversations/",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | ConversationListResponseSchema | None:
    if response.status_code == 200:
        response_200 = ConversationListResponseSchema.from_dict(response.json())

        return response_200

    if response.status_code == 401:
        response_401 = cast(Any, None)
        return response_401

    if response.status_code == 403:
        response_403 = cast(Any, None)
        return response_403

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Any | ConversationListResponseSchema]:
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
    agent: int | None | Unset = UNSET,
    search: None | str | Unset = UNSET,
    is_bookmarked: bool | None | Unset = UNSET,
) -> Response[Any | ConversationListResponseSchema]:
    """List conversations

     List conversations for the current user.

    Returns conversations created by the current user within their organisation.
    Conversations created by an agent execution are not listed; open them
    through the execution instead.
    Results are paginated and ordered by most recent first.
    State/messages are not included in list response for performance.

    Args:
        skip (int | Unset): Number of items to skip Default: 0.
        limit (int | Unset): Maximum number of items to return Default: 25.
        agent (int | None | Unset): Filter conversations by agent ID (optional)
        search (None | str | Unset): Filter conversations by subject (optional, case-insensitive,
            partial match)
        is_bookmarked (bool | None | Unset): Filter conversations by bookmark state (optional)

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ConversationListResponseSchema]
    """

    kwargs = _get_kwargs(
        skip=skip,
        limit=limit,
        agent=agent,
        search=search,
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
    agent: int | None | Unset = UNSET,
    search: None | str | Unset = UNSET,
    is_bookmarked: bool | None | Unset = UNSET,
) -> Any | ConversationListResponseSchema | None:
    """List conversations

     List conversations for the current user.

    Returns conversations created by the current user within their organisation.
    Conversations created by an agent execution are not listed; open them
    through the execution instead.
    Results are paginated and ordered by most recent first.
    State/messages are not included in list response for performance.

    Args:
        skip (int | Unset): Number of items to skip Default: 0.
        limit (int | Unset): Maximum number of items to return Default: 25.
        agent (int | None | Unset): Filter conversations by agent ID (optional)
        search (None | str | Unset): Filter conversations by subject (optional, case-insensitive,
            partial match)
        is_bookmarked (bool | None | Unset): Filter conversations by bookmark state (optional)

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ConversationListResponseSchema
    """

    return sync_detailed(
        client=client,
        skip=skip,
        limit=limit,
        agent=agent,
        search=search,
        is_bookmarked=is_bookmarked,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    skip: int | Unset = 0,
    limit: int | Unset = 25,
    agent: int | None | Unset = UNSET,
    search: None | str | Unset = UNSET,
    is_bookmarked: bool | None | Unset = UNSET,
) -> Response[Any | ConversationListResponseSchema]:
    """List conversations

     List conversations for the current user.

    Returns conversations created by the current user within their organisation.
    Conversations created by an agent execution are not listed; open them
    through the execution instead.
    Results are paginated and ordered by most recent first.
    State/messages are not included in list response for performance.

    Args:
        skip (int | Unset): Number of items to skip Default: 0.
        limit (int | Unset): Maximum number of items to return Default: 25.
        agent (int | None | Unset): Filter conversations by agent ID (optional)
        search (None | str | Unset): Filter conversations by subject (optional, case-insensitive,
            partial match)
        is_bookmarked (bool | None | Unset): Filter conversations by bookmark state (optional)

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ConversationListResponseSchema]
    """

    kwargs = _get_kwargs(
        skip=skip,
        limit=limit,
        agent=agent,
        search=search,
        is_bookmarked=is_bookmarked,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    skip: int | Unset = 0,
    limit: int | Unset = 25,
    agent: int | None | Unset = UNSET,
    search: None | str | Unset = UNSET,
    is_bookmarked: bool | None | Unset = UNSET,
) -> Any | ConversationListResponseSchema | None:
    """List conversations

     List conversations for the current user.

    Returns conversations created by the current user within their organisation.
    Conversations created by an agent execution are not listed; open them
    through the execution instead.
    Results are paginated and ordered by most recent first.
    State/messages are not included in list response for performance.

    Args:
        skip (int | Unset): Number of items to skip Default: 0.
        limit (int | Unset): Maximum number of items to return Default: 25.
        agent (int | None | Unset): Filter conversations by agent ID (optional)
        search (None | str | Unset): Filter conversations by subject (optional, case-insensitive,
            partial match)
        is_bookmarked (bool | None | Unset): Filter conversations by bookmark state (optional)

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ConversationListResponseSchema
    """

    return (
        await asyncio_detailed(
            client=client,
            skip=skip,
            limit=limit,
            agent=agent,
            search=search,
            is_bookmarked=is_bookmarked,
        )
    ).parsed
