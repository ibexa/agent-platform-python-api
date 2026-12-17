from http import HTTPStatus
from typing import Any, cast

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.suggest_document_title_payload_schema import (
    SuggestDocumentTitlePayloadSchema,
)
from ...models.suggest_document_title_response_schema import (
    SuggestDocumentTitleResponseSchema,
)
from ...types import Response


def _get_kwargs(
    *,
    body: SuggestDocumentTitlePayloadSchema,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/knowledge-base/nodes/suggest-title",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | SuggestDocumentTitleResponseSchema | None:
    if response.status_code == 200:
        response_200 = SuggestDocumentTitleResponseSchema.from_dict(response.json())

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

    if response.status_code == 424:
        response_424 = cast(Any, None)
        return response_424

    if response.status_code == 503:
        response_503 = cast(Any, None)
        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Any | SuggestDocumentTitleResponseSchema]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: SuggestDocumentTitlePayloadSchema,
) -> Response[Any | SuggestDocumentTitleResponseSchema]:
    """Suggest document title

     Generate a title suggestion for a not-yet-created document from its Markdown body.

    400 if `markdown` is blank. If the suggested title exactly matches
    (case-insensitively) an existing node's name anywhere in the caller's
    organisation, a disambiguating " (n)" is appended. 503 if no usable
    language model provider is configured for the organisation, and 424 if the
    provider refuses the call because its own account has run out of credits
    or quota, or because it is rate limiting requests.

    Args:
        body (SuggestDocumentTitlePayloadSchema): Request schema for generating a document title
            suggestion.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | SuggestDocumentTitleResponseSchema]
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
    body: SuggestDocumentTitlePayloadSchema,
) -> Any | SuggestDocumentTitleResponseSchema | None:
    """Suggest document title

     Generate a title suggestion for a not-yet-created document from its Markdown body.

    400 if `markdown` is blank. If the suggested title exactly matches
    (case-insensitively) an existing node's name anywhere in the caller's
    organisation, a disambiguating " (n)" is appended. 503 if no usable
    language model provider is configured for the organisation, and 424 if the
    provider refuses the call because its own account has run out of credits
    or quota, or because it is rate limiting requests.

    Args:
        body (SuggestDocumentTitlePayloadSchema): Request schema for generating a document title
            suggestion.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | SuggestDocumentTitleResponseSchema
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: SuggestDocumentTitlePayloadSchema,
) -> Response[Any | SuggestDocumentTitleResponseSchema]:
    """Suggest document title

     Generate a title suggestion for a not-yet-created document from its Markdown body.

    400 if `markdown` is blank. If the suggested title exactly matches
    (case-insensitively) an existing node's name anywhere in the caller's
    organisation, a disambiguating " (n)" is appended. 503 if no usable
    language model provider is configured for the organisation, and 424 if the
    provider refuses the call because its own account has run out of credits
    or quota, or because it is rate limiting requests.

    Args:
        body (SuggestDocumentTitlePayloadSchema): Request schema for generating a document title
            suggestion.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | SuggestDocumentTitleResponseSchema]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: SuggestDocumentTitlePayloadSchema,
) -> Any | SuggestDocumentTitleResponseSchema | None:
    """Suggest document title

     Generate a title suggestion for a not-yet-created document from its Markdown body.

    400 if `markdown` is blank. If the suggested title exactly matches
    (case-insensitively) an existing node's name anywhere in the caller's
    organisation, a disambiguating " (n)" is appended. 503 if no usable
    language model provider is configured for the organisation, and 424 if the
    provider refuses the call because its own account has run out of credits
    or quota, or because it is rate limiting requests.

    Args:
        body (SuggestDocumentTitlePayloadSchema): Request schema for generating a document title
            suggestion.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | SuggestDocumentTitleResponseSchema
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
