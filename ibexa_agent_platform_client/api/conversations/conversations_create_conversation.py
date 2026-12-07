from http import HTTPStatus
from typing import Any, cast

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.conversation_response_schema import ConversationResponseSchema
from ...models.create_conversation_payload_schema import CreateConversationPayloadSchema
from ...types import Response


def _get_kwargs(
    *,
    body: CreateConversationPayloadSchema,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/conversations/",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | ConversationResponseSchema | None:
    if response.status_code == 201:
        response_201 = ConversationResponseSchema.from_dict(response.json())

        return response_201

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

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
) -> Response[Any | ConversationResponseSchema]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: CreateConversationPayloadSchema,
) -> Response[Any | ConversationResponseSchema]:
    """Create Conversation

     Create a new (empty) conversation for an agent.

    Users can only create conversations for agents within their organisation.
    No message is sent here — send the first message (optionally with attached
    files) via ``POST /conversations/{id}/messages``.

    Args:
        body (CreateConversationPayloadSchema): Pydantic schema for creating a conversation shell.

            Creation no longer sends the first message — create the conversation, then
            send messages via ``POST /conversations/{id}/messages``.

            ``agent_id`` is optional.  When omitted (or explicitly ``null``) the service
            falls back to the organisation's default assistant agent.  If no default is
            configured a ``400 Bad Request`` is returned.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ConversationResponseSchema]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    body: CreateConversationPayloadSchema,
) -> Any | ConversationResponseSchema | None:
    """Create Conversation

     Create a new (empty) conversation for an agent.

    Users can only create conversations for agents within their organisation.
    No message is sent here — send the first message (optionally with attached
    files) via ``POST /conversations/{id}/messages``.

    Args:
        body (CreateConversationPayloadSchema): Pydantic schema for creating a conversation shell.

            Creation no longer sends the first message — create the conversation, then
            send messages via ``POST /conversations/{id}/messages``.

            ``agent_id`` is optional.  When omitted (or explicitly ``null``) the service
            falls back to the organisation's default assistant agent.  If no default is
            configured a ``400 Bad Request`` is returned.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ConversationResponseSchema
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: CreateConversationPayloadSchema,
) -> Response[Any | ConversationResponseSchema]:
    """Create Conversation

     Create a new (empty) conversation for an agent.

    Users can only create conversations for agents within their organisation.
    No message is sent here — send the first message (optionally with attached
    files) via ``POST /conversations/{id}/messages``.

    Args:
        body (CreateConversationPayloadSchema): Pydantic schema for creating a conversation shell.

            Creation no longer sends the first message — create the conversation, then
            send messages via ``POST /conversations/{id}/messages``.

            ``agent_id`` is optional.  When omitted (or explicitly ``null``) the service
            falls back to the organisation's default assistant agent.  If no default is
            configured a ``400 Bad Request`` is returned.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ConversationResponseSchema]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: CreateConversationPayloadSchema,
) -> Any | ConversationResponseSchema | None:
    """Create Conversation

     Create a new (empty) conversation for an agent.

    Users can only create conversations for agents within their organisation.
    No message is sent here — send the first message (optionally with attached
    files) via ``POST /conversations/{id}/messages``.

    Args:
        body (CreateConversationPayloadSchema): Pydantic schema for creating a conversation shell.

            Creation no longer sends the first message — create the conversation, then
            send messages via ``POST /conversations/{id}/messages``.

            ``agent_id`` is optional.  When omitted (or explicitly ``null``) the service
            falls back to the organisation's default assistant agent.  If no default is
            configured a ``400 Bad Request`` is returned.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ConversationResponseSchema
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
