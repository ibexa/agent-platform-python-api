from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.conversation_response_schema import ConversationResponseSchema
from ...models.update_conversation_payload_schema import UpdateConversationPayloadSchema
from ...types import Response


def _get_kwargs(
    conversation_id: int,
    *,
    body: UpdateConversationPayloadSchema,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/api/v1/conversations/{conversation_id}".format(
            conversation_id=quote(str(conversation_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | ConversationResponseSchema | None:
    if response.status_code == 200:
        response_200 = ConversationResponseSchema.from_dict(response.json())

        return response_200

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
    conversation_id: int,
    *,
    client: AuthenticatedClient,
    body: UpdateConversationPayloadSchema,
) -> Response[Any | ConversationResponseSchema]:
    """Update Conversation

     Update a conversation's editable metadata (subject, context).

    Users can only update conversations they created. Fields are applied with
    PATCH semantics: an omitted field is left unchanged, a ``null`` field is
    cleared. Typically used to refresh ``context`` when the user switches page
    during an agent conversation.

    Args:
        conversation_id (int):
        body (UpdateConversationPayloadSchema): Pydantic schema for updating a conversation's
            editable metadata.

            Fields are applied with PATCH semantics: an omitted field is left unchanged,
            while a field sent as ``null`` clears the stored value. ``context`` fully
            replaces the stored mapping (no deep merge).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ConversationResponseSchema]
    """

    kwargs = _get_kwargs(
        conversation_id=conversation_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    conversation_id: int,
    *,
    client: AuthenticatedClient,
    body: UpdateConversationPayloadSchema,
) -> Any | ConversationResponseSchema | None:
    """Update Conversation

     Update a conversation's editable metadata (subject, context).

    Users can only update conversations they created. Fields are applied with
    PATCH semantics: an omitted field is left unchanged, a ``null`` field is
    cleared. Typically used to refresh ``context`` when the user switches page
    during an agent conversation.

    Args:
        conversation_id (int):
        body (UpdateConversationPayloadSchema): Pydantic schema for updating a conversation's
            editable metadata.

            Fields are applied with PATCH semantics: an omitted field is left unchanged,
            while a field sent as ``null`` clears the stored value. ``context`` fully
            replaces the stored mapping (no deep merge).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ConversationResponseSchema
    """

    return sync_detailed(
        conversation_id=conversation_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    conversation_id: int,
    *,
    client: AuthenticatedClient,
    body: UpdateConversationPayloadSchema,
) -> Response[Any | ConversationResponseSchema]:
    """Update Conversation

     Update a conversation's editable metadata (subject, context).

    Users can only update conversations they created. Fields are applied with
    PATCH semantics: an omitted field is left unchanged, a ``null`` field is
    cleared. Typically used to refresh ``context`` when the user switches page
    during an agent conversation.

    Args:
        conversation_id (int):
        body (UpdateConversationPayloadSchema): Pydantic schema for updating a conversation's
            editable metadata.

            Fields are applied with PATCH semantics: an omitted field is left unchanged,
            while a field sent as ``null`` clears the stored value. ``context`` fully
            replaces the stored mapping (no deep merge).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ConversationResponseSchema]
    """

    kwargs = _get_kwargs(
        conversation_id=conversation_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    conversation_id: int,
    *,
    client: AuthenticatedClient,
    body: UpdateConversationPayloadSchema,
) -> Any | ConversationResponseSchema | None:
    """Update Conversation

     Update a conversation's editable metadata (subject, context).

    Users can only update conversations they created. Fields are applied with
    PATCH semantics: an omitted field is left unchanged, a ``null`` field is
    cleared. Typically used to refresh ``context`` when the user switches page
    during an agent conversation.

    Args:
        conversation_id (int):
        body (UpdateConversationPayloadSchema): Pydantic schema for updating a conversation's
            editable metadata.

            Fields are applied with PATCH semantics: an omitted field is left unchanged,
            while a field sent as ``null`` clears the stored value. ``context`` fully
            replaces the stored mapping (no deep merge).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ConversationResponseSchema
    """

    return (
        await asyncio_detailed(
            conversation_id=conversation_id,
            client=client,
            body=body,
        )
    ).parsed
