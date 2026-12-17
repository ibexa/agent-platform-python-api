from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.receive_webhook_body_type_0 import ReceiveWebhookBodyType0
from ...models.webhook_response_schema import WebhookResponseSchema
from ...types import UNSET, Response, Unset


def _get_kwargs(
    token: str,
    *,
    body: None | ReceiveWebhookBodyType0 | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/webhooks/{token}".format(
            token=quote(str(token), safe=""),
        ),
    }

    if isinstance(body, ReceiveWebhookBodyType0):
        _kwargs["json"] = body.to_dict()
    elif not isinstance(body, Unset):
        _kwargs["json"] = body

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | WebhookResponseSchema | None:
    if response.status_code == 202:
        response_202 = WebhookResponseSchema.from_dict(response.json())

        return response_202

    if response.status_code == 401:
        response_401 = cast(Any, None)
        return response_401

    if response.status_code == 403:
        response_403 = cast(Any, None)
        return response_403

    if response.status_code == 404:
        response_404 = cast(Any, None)
        return response_404

    if response.status_code == 409:
        response_409 = cast(Any, None)
        return response_409

    if response.status_code == 413:
        response_413 = cast(Any, None)
        return response_413

    if response.status_code == 429:
        response_429 = cast(Any, None)
        return response_429

    if response.status_code == 503:
        response_503 = cast(Any, None)
        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Any | WebhookResponseSchema]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    token: str,
    *,
    client: AuthenticatedClient | Client,
    body: None | ReceiveWebhookBodyType0 | Unset = UNSET,
) -> Response[Any | WebhookResponseSchema]:
    """Receive webhook

     Public endpoint for receiving inbound webhook requests. No authentication required.

    Args:
        token (str):
        body (None | ReceiveWebhookBodyType0 | Unset): JSON payload forwarded to the agent as
            execution arguments.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | WebhookResponseSchema]
    """

    kwargs = _get_kwargs(
        token=token,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    token: str,
    *,
    client: AuthenticatedClient | Client,
    body: None | ReceiveWebhookBodyType0 | Unset = UNSET,
) -> Any | WebhookResponseSchema | None:
    """Receive webhook

     Public endpoint for receiving inbound webhook requests. No authentication required.

    Args:
        token (str):
        body (None | ReceiveWebhookBodyType0 | Unset): JSON payload forwarded to the agent as
            execution arguments.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | WebhookResponseSchema
    """

    return sync_detailed(
        token=token,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    token: str,
    *,
    client: AuthenticatedClient | Client,
    body: None | ReceiveWebhookBodyType0 | Unset = UNSET,
) -> Response[Any | WebhookResponseSchema]:
    """Receive webhook

     Public endpoint for receiving inbound webhook requests. No authentication required.

    Args:
        token (str):
        body (None | ReceiveWebhookBodyType0 | Unset): JSON payload forwarded to the agent as
            execution arguments.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | WebhookResponseSchema]
    """

    kwargs = _get_kwargs(
        token=token,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    token: str,
    *,
    client: AuthenticatedClient | Client,
    body: None | ReceiveWebhookBodyType0 | Unset = UNSET,
) -> Any | WebhookResponseSchema | None:
    """Receive webhook

     Public endpoint for receiving inbound webhook requests. No authentication required.

    Args:
        token (str):
        body (None | ReceiveWebhookBodyType0 | Unset): JSON payload forwarded to the agent as
            execution arguments.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | WebhookResponseSchema
    """

    return (
        await asyncio_detailed(
            token=token,
            client=client,
            body=body,
        )
    ).parsed
