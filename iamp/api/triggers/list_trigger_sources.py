from http import HTTPStatus
from typing import Any, cast

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.trigger_source_list_response_schema import (
    TriggerSourceListResponseSchema,
)
from ...types import Response


def _get_kwargs() -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/triggers/sources",
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | TriggerSourceListResponseSchema | None:
    if response.status_code == 200:
        response_200 = TriggerSourceListResponseSchema.from_dict(response.json())

        return response_200

    if response.status_code == 401:
        response_401 = cast(Any, None)
        return response_401

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Any | TriggerSourceListResponseSchema]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
) -> Response[Any | TriggerSourceListResponseSchema]:
    """List trigger sources

     List the trigger sources available for new triggers, each with its categories.

    A source groups definitions, e.g. General (manual, scheduler and webhook),
    Platform, or a 3rd-party system such as Slack. Sources are sorted
    alphabetically by label (case-insensitive), and so are each source's
    categories, which are those of the definitions it offers. Pass a source's
    `id` or one of its categories' `id` to `GET /triggers/definitions` to list
    the matching definitions.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | TriggerSourceListResponseSchema]
    """

    kwargs = _get_kwargs()

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
) -> Any | TriggerSourceListResponseSchema | None:
    """List trigger sources

     List the trigger sources available for new triggers, each with its categories.

    A source groups definitions, e.g. General (manual, scheduler and webhook),
    Platform, or a 3rd-party system such as Slack. Sources are sorted
    alphabetically by label (case-insensitive), and so are each source's
    categories, which are those of the definitions it offers. Pass a source's
    `id` or one of its categories' `id` to `GET /triggers/definitions` to list
    the matching definitions.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | TriggerSourceListResponseSchema
    """

    return sync_detailed(
        client=client,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
) -> Response[Any | TriggerSourceListResponseSchema]:
    """List trigger sources

     List the trigger sources available for new triggers, each with its categories.

    A source groups definitions, e.g. General (manual, scheduler and webhook),
    Platform, or a 3rd-party system such as Slack. Sources are sorted
    alphabetically by label (case-insensitive), and so are each source's
    categories, which are those of the definitions it offers. Pass a source's
    `id` or one of its categories' `id` to `GET /triggers/definitions` to list
    the matching definitions.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | TriggerSourceListResponseSchema]
    """

    kwargs = _get_kwargs()

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
) -> Any | TriggerSourceListResponseSchema | None:
    """List trigger sources

     List the trigger sources available for new triggers, each with its categories.

    A source groups definitions, e.g. General (manual, scheduler and webhook),
    Platform, or a 3rd-party system such as Slack. Sources are sorted
    alphabetically by label (case-insensitive), and so are each source's
    categories, which are those of the definitions it offers. Pass a source's
    `id` or one of its categories' `id` to `GET /triggers/definitions` to list
    the matching definitions.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | TriggerSourceListResponseSchema
    """

    return (
        await asyncio_detailed(
            client=client,
        )
    ).parsed
