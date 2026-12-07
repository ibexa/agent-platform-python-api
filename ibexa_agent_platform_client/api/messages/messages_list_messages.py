from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.message_list_response_schema import MessageListResponseSchema
from ...types import UNSET, Response, Unset


def _get_kwargs(
    conversation_id: int,
    *,
    cursor: None | str | Unset = UNSET,
    limit: int | Unset = 25,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_cursor: None | str | Unset
    if isinstance(cursor, Unset):
        json_cursor = UNSET
    else:
        json_cursor = cursor
    params["cursor"] = json_cursor

    params["limit"] = limit

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/conversations/{conversation_id}/messages/".format(
            conversation_id=quote(str(conversation_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | MessageListResponseSchema | None:
    if response.status_code == 200:
        response_200 = MessageListResponseSchema.from_dict(response.json())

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
) -> Response[Any | MessageListResponseSchema]:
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
    cursor: None | str | Unset = UNSET,
    limit: int | Unset = 25,
) -> Response[Any | MessageListResponseSchema]:
    """List Messages

     List messages for a conversation with cursor-based pagination.

    Messages are returned in reverse chronological order (newest first).
    Use the `next_cursor` from the response to fetch the next page.

    - Omit cursor to start from the newest message
    - Use next_cursor to paginate through older messages

    Args:
        conversation_id (int):
        cursor (None | str | Unset): Pagination cursor (base64 encoded)
        limit (int | Unset): Maximum number of messages to return Default: 25.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | MessageListResponseSchema]
    """

    kwargs = _get_kwargs(
        conversation_id=conversation_id,
        cursor=cursor,
        limit=limit,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    conversation_id: int,
    *,
    client: AuthenticatedClient,
    cursor: None | str | Unset = UNSET,
    limit: int | Unset = 25,
) -> Any | MessageListResponseSchema | None:
    """List Messages

     List messages for a conversation with cursor-based pagination.

    Messages are returned in reverse chronological order (newest first).
    Use the `next_cursor` from the response to fetch the next page.

    - Omit cursor to start from the newest message
    - Use next_cursor to paginate through older messages

    Args:
        conversation_id (int):
        cursor (None | str | Unset): Pagination cursor (base64 encoded)
        limit (int | Unset): Maximum number of messages to return Default: 25.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | MessageListResponseSchema
    """

    return sync_detailed(
        conversation_id=conversation_id,
        client=client,
        cursor=cursor,
        limit=limit,
    ).parsed


async def asyncio_detailed(
    conversation_id: int,
    *,
    client: AuthenticatedClient,
    cursor: None | str | Unset = UNSET,
    limit: int | Unset = 25,
) -> Response[Any | MessageListResponseSchema]:
    """List Messages

     List messages for a conversation with cursor-based pagination.

    Messages are returned in reverse chronological order (newest first).
    Use the `next_cursor` from the response to fetch the next page.

    - Omit cursor to start from the newest message
    - Use next_cursor to paginate through older messages

    Args:
        conversation_id (int):
        cursor (None | str | Unset): Pagination cursor (base64 encoded)
        limit (int | Unset): Maximum number of messages to return Default: 25.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | MessageListResponseSchema]
    """

    kwargs = _get_kwargs(
        conversation_id=conversation_id,
        cursor=cursor,
        limit=limit,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    conversation_id: int,
    *,
    client: AuthenticatedClient,
    cursor: None | str | Unset = UNSET,
    limit: int | Unset = 25,
) -> Any | MessageListResponseSchema | None:
    """List Messages

     List messages for a conversation with cursor-based pagination.

    Messages are returned in reverse chronological order (newest first).
    Use the `next_cursor` from the response to fetch the next page.

    - Omit cursor to start from the newest message
    - Use next_cursor to paginate through older messages

    Args:
        conversation_id (int):
        cursor (None | str | Unset): Pagination cursor (base64 encoded)
        limit (int | Unset): Maximum number of messages to return Default: 25.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | MessageListResponseSchema
    """

    return (
        await asyncio_detailed(
            conversation_id=conversation_id,
            client=client,
            cursor=cursor,
            limit=limit,
        )
    ).parsed
