from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.remote_source_webhook_response_schema import (
    RemoteSourceWebhookResponseSchema,
)
from ...types import Response


def _get_kwargs(
    token: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/webhooks/sources/{token}".format(
            token=quote(str(token), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | RemoteSourceWebhookResponseSchema | None:
    if response.status_code == 202:
        response_202 = RemoteSourceWebhookResponseSchema.from_dict(response.json())

        return response_202

    if response.status_code == 401:
        response_401 = cast(Any, None)
        return response_401

    if response.status_code == 404:
        response_404 = cast(Any, None)
        return response_404

    if response.status_code == 413:
        response_413 = cast(Any, None)
        return response_413

    if response.status_code == 500:
        response_500 = cast(Any, None)
        return response_500

    if response.status_code == 503:
        response_503 = cast(Any, None)
        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Any | RemoteSourceWebhookResponseSchema]:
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
) -> Response[Any | RemoteSourceWebhookResponseSchema]:
    """Receive a remote trigger source delivery

     Public endpoint a 3rd-party system calls with all of a remote trigger source's events, for a type
    whose vendor delivers to one URL per connection. `token` is the source's inbound token (its
    `inbound_url`), not a trigger's. The request is verified with the source's secrets and handled for
    every active trigger of the source whose definition is the delivered event. No authentication header
    is required.

    Args:
        token (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RemoteSourceWebhookResponseSchema]
    """

    kwargs = _get_kwargs(
        token=token,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    token: str,
    *,
    client: AuthenticatedClient | Client,
) -> Any | RemoteSourceWebhookResponseSchema | None:
    """Receive a remote trigger source delivery

     Public endpoint a 3rd-party system calls with all of a remote trigger source's events, for a type
    whose vendor delivers to one URL per connection. `token` is the source's inbound token (its
    `inbound_url`), not a trigger's. The request is verified with the source's secrets and handled for
    every active trigger of the source whose definition is the delivered event. No authentication header
    is required.

    Args:
        token (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RemoteSourceWebhookResponseSchema
    """

    return sync_detailed(
        token=token,
        client=client,
    ).parsed


async def asyncio_detailed(
    token: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Any | RemoteSourceWebhookResponseSchema]:
    """Receive a remote trigger source delivery

     Public endpoint a 3rd-party system calls with all of a remote trigger source's events, for a type
    whose vendor delivers to one URL per connection. `token` is the source's inbound token (its
    `inbound_url`), not a trigger's. The request is verified with the source's secrets and handled for
    every active trigger of the source whose definition is the delivered event. No authentication header
    is required.

    Args:
        token (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RemoteSourceWebhookResponseSchema]
    """

    kwargs = _get_kwargs(
        token=token,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    token: str,
    *,
    client: AuthenticatedClient | Client,
) -> Any | RemoteSourceWebhookResponseSchema | None:
    """Receive a remote trigger source delivery

     Public endpoint a 3rd-party system calls with all of a remote trigger source's events, for a type
    whose vendor delivers to one URL per connection. `token` is the source's inbound token (its
    `inbound_url`), not a trigger's. The request is verified with the source's secrets and handled for
    every active trigger of the source whose definition is the delivered event. No authentication header
    is required.

    Args:
        token (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RemoteSourceWebhookResponseSchema
    """

    return (
        await asyncio_detailed(
            token=token,
            client=client,
        )
    ).parsed
