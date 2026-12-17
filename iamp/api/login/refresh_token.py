from http import HTTPStatus
from typing import Any, cast

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.access_token_response_schema import AccessTokenResponseSchema
from ...models.refresh_token_request_schema import RefreshTokenRequestSchema
from ...types import Response


def _get_kwargs(
    *,
    body: RefreshTokenRequestSchema,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/login/refresh-token",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> AccessTokenResponseSchema | Any | None:
    if response.status_code == 200:
        response_200 = AccessTokenResponseSchema.from_dict(response.json())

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
) -> Response[AccessTokenResponseSchema | Any]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: RefreshTokenRequestSchema,
) -> Response[AccessTokenResponseSchema | Any]:
    """Refresh access token

     Refresh access token using a valid refresh token.

    Exchange a valid refresh token for a new access token and refresh token pair.
    No authentication header required.

    **Token Rotation**: Each refresh token can only be used once. After use, the old
    refresh token is invalidated and a new one is returned. This provides security
    against token theft.

    **Reuse Detection**: If a previously used refresh token is submitted, all refresh
    tokens for the user are revoked as a security measure.

    Args:
        body (RefreshTokenRequestSchema): Request schema for refresh token endpoint.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AccessTokenResponseSchema | Any]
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
    client: AuthenticatedClient | Client,
    body: RefreshTokenRequestSchema,
) -> AccessTokenResponseSchema | Any | None:
    """Refresh access token

     Refresh access token using a valid refresh token.

    Exchange a valid refresh token for a new access token and refresh token pair.
    No authentication header required.

    **Token Rotation**: Each refresh token can only be used once. After use, the old
    refresh token is invalidated and a new one is returned. This provides security
    against token theft.

    **Reuse Detection**: If a previously used refresh token is submitted, all refresh
    tokens for the user are revoked as a security measure.

    Args:
        body (RefreshTokenRequestSchema): Request schema for refresh token endpoint.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AccessTokenResponseSchema | Any
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: RefreshTokenRequestSchema,
) -> Response[AccessTokenResponseSchema | Any]:
    """Refresh access token

     Refresh access token using a valid refresh token.

    Exchange a valid refresh token for a new access token and refresh token pair.
    No authentication header required.

    **Token Rotation**: Each refresh token can only be used once. After use, the old
    refresh token is invalidated and a new one is returned. This provides security
    against token theft.

    **Reuse Detection**: If a previously used refresh token is submitted, all refresh
    tokens for the user are revoked as a security measure.

    Args:
        body (RefreshTokenRequestSchema): Request schema for refresh token endpoint.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AccessTokenResponseSchema | Any]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: RefreshTokenRequestSchema,
) -> AccessTokenResponseSchema | Any | None:
    """Refresh access token

     Refresh access token using a valid refresh token.

    Exchange a valid refresh token for a new access token and refresh token pair.
    No authentication header required.

    **Token Rotation**: Each refresh token can only be used once. After use, the old
    refresh token is invalidated and a new one is returned. This provides security
    against token theft.

    **Reuse Detection**: If a previously used refresh token is submitted, all refresh
    tokens for the user are revoked as a security measure.

    Args:
        body (RefreshTokenRequestSchema): Request schema for refresh token endpoint.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AccessTokenResponseSchema | Any
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
