from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.conversation_bookmark_payload_schema import (
    ConversationBookmarkPayloadSchema,
)
from ...types import Response


def _get_kwargs(
    conversation_id: int,
    *,
    body: ConversationBookmarkPayloadSchema,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/api/v1/conversations/{conversation_id}/bookmark".format(
            conversation_id=quote(str(conversation_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | None:
    if response.status_code == 204:
        return None

    if response.status_code == 401:
        return None

    if response.status_code == 403:
        return None

    if response.status_code == 404:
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
    conversation_id: int,
    *,
    client: AuthenticatedClient,
    body: ConversationBookmarkPayloadSchema,
) -> Response[Any]:
    """Bookmark Conversation

     Bookmark or unbookmark a conversation.

    Bookmarked conversations are exempt from the automatic retention purge.
    Users can only bookmark conversations they created.

    Args:
        conversation_id (int):
        body (ConversationBookmarkPayloadSchema): Pydantic schema for bookmarking or unbookmarking
            a conversation.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
    """

    kwargs = _get_kwargs(
        conversation_id=conversation_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


async def asyncio_detailed(
    conversation_id: int,
    *,
    client: AuthenticatedClient,
    body: ConversationBookmarkPayloadSchema,
) -> Response[Any]:
    """Bookmark Conversation

     Bookmark or unbookmark a conversation.

    Bookmarked conversations are exempt from the automatic retention purge.
    Users can only bookmark conversations they created.

    Args:
        conversation_id (int):
        body (ConversationBookmarkPayloadSchema): Pydantic schema for bookmarking or unbookmarking
            a conversation.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
    """

    kwargs = _get_kwargs(
        conversation_id=conversation_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)
