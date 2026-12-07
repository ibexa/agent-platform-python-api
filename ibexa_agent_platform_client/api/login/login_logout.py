from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.refresh_token_request_schema import RefreshTokenRequestSchema
from ...types import Response


def _get_kwargs(
    *,
    body: RefreshTokenRequestSchema,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/logout",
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
    *,
    client: AuthenticatedClient,
    body: RefreshTokenRequestSchema,
) -> Response[Any]:
    """Logout

     Logout by revoking the provided refresh token.

    Requires a valid access token. This endpoint invalidates the given refresh token
    so it can no longer be used to obtain new access tokens. The operation is
    idempotent — calling it with an already-revoked or non-existent token will still
    return 204.

    Clients should also discard the access token locally after calling this endpoint.

    Args:
        body (RefreshTokenRequestSchema): Request schema for refresh token endpoint.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: RefreshTokenRequestSchema,
) -> Response[Any]:
    """Logout

     Logout by revoking the provided refresh token.

    Requires a valid access token. This endpoint invalidates the given refresh token
    so it can no longer be used to obtain new access tokens. The operation is
    idempotent — calling it with an already-revoked or non-existent token will still
    return 204.

    Clients should also discard the access token locally after calling this endpoint.

    Args:
        body (RefreshTokenRequestSchema): Request schema for refresh token endpoint.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)
