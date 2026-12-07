from http import HTTPStatus
from typing import Any, cast

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.access_token_response_schema import AccessTokenResponseSchema
from ...models.body_login_login import BodyLoginLogin
from ...types import Response


def _get_kwargs(
    *,
    body: BodyLoginLogin,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/login/access-token",
    }

    _kwargs["data"] = body.to_dict()
    headers["Content-Type"] = "application/x-www-form-urlencoded"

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
    body: BodyLoginLogin,
) -> Response[AccessTokenResponseSchema | Any]:
    """Login

     OAuth2 compatible token login.

    Authenticate with email and password to receive an access token and refresh token.

    - **username**: User's email address (named 'username' for OAuth2 compatibility)
    - **password**: User's password

    Returns a JSON object with three fields:
    - **access_token**: Short-lived JWT for authenticating API requests
    - **refresh_token**: Long-lived opaque token for obtaining new access tokens
      without re-authenticating (via the `/login/refresh-token` endpoint)
    - **token_type**: Always `"bearer"`

    Note: This response shape differs from a standard OAuth2 token response by including
    the `refresh_token` field alongside the `access_token`.

    Args:
        body (BodyLoginLogin):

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
    body: BodyLoginLogin,
) -> AccessTokenResponseSchema | Any | None:
    """Login

     OAuth2 compatible token login.

    Authenticate with email and password to receive an access token and refresh token.

    - **username**: User's email address (named 'username' for OAuth2 compatibility)
    - **password**: User's password

    Returns a JSON object with three fields:
    - **access_token**: Short-lived JWT for authenticating API requests
    - **refresh_token**: Long-lived opaque token for obtaining new access tokens
      without re-authenticating (via the `/login/refresh-token` endpoint)
    - **token_type**: Always `"bearer"`

    Note: This response shape differs from a standard OAuth2 token response by including
    the `refresh_token` field alongside the `access_token`.

    Args:
        body (BodyLoginLogin):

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
    body: BodyLoginLogin,
) -> Response[AccessTokenResponseSchema | Any]:
    """Login

     OAuth2 compatible token login.

    Authenticate with email and password to receive an access token and refresh token.

    - **username**: User's email address (named 'username' for OAuth2 compatibility)
    - **password**: User's password

    Returns a JSON object with three fields:
    - **access_token**: Short-lived JWT for authenticating API requests
    - **refresh_token**: Long-lived opaque token for obtaining new access tokens
      without re-authenticating (via the `/login/refresh-token` endpoint)
    - **token_type**: Always `"bearer"`

    Note: This response shape differs from a standard OAuth2 token response by including
    the `refresh_token` field alongside the `access_token`.

    Args:
        body (BodyLoginLogin):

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
    body: BodyLoginLogin,
) -> AccessTokenResponseSchema | Any | None:
    """Login

     OAuth2 compatible token login.

    Authenticate with email and password to receive an access token and refresh token.

    - **username**: User's email address (named 'username' for OAuth2 compatibility)
    - **password**: User's password

    Returns a JSON object with three fields:
    - **access_token**: Short-lived JWT for authenticating API requests
    - **refresh_token**: Long-lived opaque token for obtaining new access tokens
      without re-authenticating (via the `/login/refresh-token` endpoint)
    - **token_type**: Always `"bearer"`

    Note: This response shape differs from a standard OAuth2 token response by including
    the `refresh_token` field alongside the `access_token`.

    Args:
        body (BodyLoginLogin):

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
