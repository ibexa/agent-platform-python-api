from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.send_message_payload_schema import SendMessagePayloadSchema
from ...models.send_message_response_schema import SendMessageResponseSchema
from ...types import UNSET, Response, Unset


def _get_kwargs(
    conversation_id: int,
    *,
    body: SendMessagePayloadSchema,
    x_tenant_key: None | str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_tenant_key, Unset):
        headers["x-tenant-key"] = x_tenant_key

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/conversations/{conversation_id}/messages/".format(
            conversation_id=quote(str(conversation_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | SendMessageResponseSchema | None:
    if response.status_code == 201:
        response_201 = SendMessageResponseSchema.from_dict(response.json())

        return response_201

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 401:
        response_401 = cast(Any, None)
        return response_401

    if response.status_code == 402:
        response_402 = cast(Any, None)
        return response_402

    if response.status_code == 403:
        response_403 = cast(Any, None)
        return response_403

    if response.status_code == 404:
        response_404 = cast(Any, None)
        return response_404

    if response.status_code == 409:
        response_409 = cast(Any, None)
        return response_409

    if response.status_code == 424:
        response_424 = cast(Any, None)
        return response_424

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Any | SendMessageResponseSchema]:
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
    body: SendMessagePayloadSchema,
    x_tenant_key: None | str | Unset = UNSET,
) -> Response[Any | SendMessageResponseSchema]:
    """Send message

     Send a message to a conversation and run the agent.

    Works for the first message and every subsequent one. ``file_ids`` reference
    files previously uploaded to this conversation (via
    ``POST /conversations/{id}/files/``) and are attached to this message.

    The agent answers in prose unless ``response_format`` asks otherwise: a chat
    turn is read by whoever sent it, so an agent that declares an output schema
    is not held to it here. Send ``response_format: "JSON"`` for a turn whose
    reply is going to be parsed.

    Requires the organisation to have credits left: a non-positive balance is
    refused with 402 and the message is not persisted. 424 when the agent's
    language model provider refuses the call because its own account has run
    out of credits or quota, or because it is rate limiting requests.

    Args:
        conversation_id (int):
        x_tenant_key (None | str | Unset):
        body (SendMessagePayloadSchema): Pydantic schema for sending a message to a conversation.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | SendMessageResponseSchema]
    """

    kwargs = _get_kwargs(
        conversation_id=conversation_id,
        body=body,
        x_tenant_key=x_tenant_key,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    conversation_id: int,
    *,
    client: AuthenticatedClient,
    body: SendMessagePayloadSchema,
    x_tenant_key: None | str | Unset = UNSET,
) -> Any | SendMessageResponseSchema | None:
    """Send message

     Send a message to a conversation and run the agent.

    Works for the first message and every subsequent one. ``file_ids`` reference
    files previously uploaded to this conversation (via
    ``POST /conversations/{id}/files/``) and are attached to this message.

    The agent answers in prose unless ``response_format`` asks otherwise: a chat
    turn is read by whoever sent it, so an agent that declares an output schema
    is not held to it here. Send ``response_format: "JSON"`` for a turn whose
    reply is going to be parsed.

    Requires the organisation to have credits left: a non-positive balance is
    refused with 402 and the message is not persisted. 424 when the agent's
    language model provider refuses the call because its own account has run
    out of credits or quota, or because it is rate limiting requests.

    Args:
        conversation_id (int):
        x_tenant_key (None | str | Unset):
        body (SendMessagePayloadSchema): Pydantic schema for sending a message to a conversation.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | SendMessageResponseSchema
    """

    return sync_detailed(
        conversation_id=conversation_id,
        client=client,
        body=body,
        x_tenant_key=x_tenant_key,
    ).parsed


async def asyncio_detailed(
    conversation_id: int,
    *,
    client: AuthenticatedClient,
    body: SendMessagePayloadSchema,
    x_tenant_key: None | str | Unset = UNSET,
) -> Response[Any | SendMessageResponseSchema]:
    """Send message

     Send a message to a conversation and run the agent.

    Works for the first message and every subsequent one. ``file_ids`` reference
    files previously uploaded to this conversation (via
    ``POST /conversations/{id}/files/``) and are attached to this message.

    The agent answers in prose unless ``response_format`` asks otherwise: a chat
    turn is read by whoever sent it, so an agent that declares an output schema
    is not held to it here. Send ``response_format: "JSON"`` for a turn whose
    reply is going to be parsed.

    Requires the organisation to have credits left: a non-positive balance is
    refused with 402 and the message is not persisted. 424 when the agent's
    language model provider refuses the call because its own account has run
    out of credits or quota, or because it is rate limiting requests.

    Args:
        conversation_id (int):
        x_tenant_key (None | str | Unset):
        body (SendMessagePayloadSchema): Pydantic schema for sending a message to a conversation.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | SendMessageResponseSchema]
    """

    kwargs = _get_kwargs(
        conversation_id=conversation_id,
        body=body,
        x_tenant_key=x_tenant_key,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    conversation_id: int,
    *,
    client: AuthenticatedClient,
    body: SendMessagePayloadSchema,
    x_tenant_key: None | str | Unset = UNSET,
) -> Any | SendMessageResponseSchema | None:
    """Send message

     Send a message to a conversation and run the agent.

    Works for the first message and every subsequent one. ``file_ids`` reference
    files previously uploaded to this conversation (via
    ``POST /conversations/{id}/files/``) and are attached to this message.

    The agent answers in prose unless ``response_format`` asks otherwise: a chat
    turn is read by whoever sent it, so an agent that declares an output schema
    is not held to it here. Send ``response_format: "JSON"`` for a turn whose
    reply is going to be parsed.

    Requires the organisation to have credits left: a non-positive balance is
    refused with 402 and the message is not persisted. 424 when the agent's
    language model provider refuses the call because its own account has run
    out of credits or quota, or because it is rate limiting requests.

    Args:
        conversation_id (int):
        x_tenant_key (None | str | Unset):
        body (SendMessagePayloadSchema): Pydantic schema for sending a message to a conversation.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | SendMessageResponseSchema
    """

    return (
        await asyncio_detailed(
            conversation_id=conversation_id,
            client=client,
            body=body,
            x_tenant_key=x_tenant_key,
        )
    ).parsed
