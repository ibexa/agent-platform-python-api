from http import HTTPStatus
from typing import Any, cast
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.trigger_definition_list_response_schema import (
    TriggerDefinitionListResponseSchema,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    source_id: list[UUID] | None | Unset = UNSET,
    category_id: list[UUID] | None | Unset = UNSET,
    search: None | str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_source_id: list[str] | None | Unset
    if isinstance(source_id, Unset):
        json_source_id = UNSET
    elif isinstance(source_id, list):
        json_source_id = []
        for source_id_type_0_item_data in source_id:
            source_id_type_0_item = str(source_id_type_0_item_data)
            json_source_id.append(source_id_type_0_item)

    else:
        json_source_id = source_id
    params["source_id"] = json_source_id

    json_category_id: list[str] | None | Unset
    if isinstance(category_id, Unset):
        json_category_id = UNSET
    elif isinstance(category_id, list):
        json_category_id = []
        for category_id_type_0_item_data in category_id:
            category_id_type_0_item = str(category_id_type_0_item_data)
            json_category_id.append(category_id_type_0_item)

    else:
        json_category_id = category_id
    params["category_id"] = json_category_id

    json_search: None | str | Unset
    if isinstance(search, Unset):
        json_search = UNSET
    else:
        json_search = search
    params["search"] = json_search

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/triggers/definitions",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | TriggerDefinitionListResponseSchema | None:
    if response.status_code == 200:
        response_200 = TriggerDefinitionListResponseSchema.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 401:
        response_401 = cast(Any, None)
        return response_401

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Any | TriggerDefinitionListResponseSchema]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    source_id: list[UUID] | None | Unset = UNSET,
    category_id: list[UUID] | None | Unset = UNSET,
    search: None | str | Unset = UNSET,
) -> Response[Any | TriggerDefinitionListResponseSchema]:
    """List trigger definitions

     List the trigger definitions available for new triggers, optionally filtered.

    Filter by `source_id` and `category_id` (from `GET /triggers/sources`) and
    by `search`, a case-insensitive match on the label or description. Repeat
    `source_id` or `category_id` to select several: a definition matches when
    it belongs to any of the given sources, or is in any of the given
    categories. Different filters compose: when several are supplied, the
    result is their intersection. An unknown id matches nothing.

    Definitions are grouped by source, with sources in the same alphabetical
    order as `GET /triggers/sources`; within a source they keep the order the
    source declares them in.

    Args:
        source_id (list[UUID] | None | Unset): Only definitions of these sources, as listed by
            `GET /triggers/sources` (repeat the parameter for multiple)
        category_id (list[UUID] | None | Unset): Only definitions in any of these categories, as
            listed under a source by `GET /triggers/sources` (repeat the parameter for multiple)
        search (None | str | Unset): Case-insensitive text the definition's label or description
            must contain

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | TriggerDefinitionListResponseSchema]
    """

    kwargs = _get_kwargs(
        source_id=source_id,
        category_id=category_id,
        search=search,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    source_id: list[UUID] | None | Unset = UNSET,
    category_id: list[UUID] | None | Unset = UNSET,
    search: None | str | Unset = UNSET,
) -> Any | TriggerDefinitionListResponseSchema | None:
    """List trigger definitions

     List the trigger definitions available for new triggers, optionally filtered.

    Filter by `source_id` and `category_id` (from `GET /triggers/sources`) and
    by `search`, a case-insensitive match on the label or description. Repeat
    `source_id` or `category_id` to select several: a definition matches when
    it belongs to any of the given sources, or is in any of the given
    categories. Different filters compose: when several are supplied, the
    result is their intersection. An unknown id matches nothing.

    Definitions are grouped by source, with sources in the same alphabetical
    order as `GET /triggers/sources`; within a source they keep the order the
    source declares them in.

    Args:
        source_id (list[UUID] | None | Unset): Only definitions of these sources, as listed by
            `GET /triggers/sources` (repeat the parameter for multiple)
        category_id (list[UUID] | None | Unset): Only definitions in any of these categories, as
            listed under a source by `GET /triggers/sources` (repeat the parameter for multiple)
        search (None | str | Unset): Case-insensitive text the definition's label or description
            must contain

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | TriggerDefinitionListResponseSchema
    """

    return sync_detailed(
        client=client,
        source_id=source_id,
        category_id=category_id,
        search=search,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    source_id: list[UUID] | None | Unset = UNSET,
    category_id: list[UUID] | None | Unset = UNSET,
    search: None | str | Unset = UNSET,
) -> Response[Any | TriggerDefinitionListResponseSchema]:
    """List trigger definitions

     List the trigger definitions available for new triggers, optionally filtered.

    Filter by `source_id` and `category_id` (from `GET /triggers/sources`) and
    by `search`, a case-insensitive match on the label or description. Repeat
    `source_id` or `category_id` to select several: a definition matches when
    it belongs to any of the given sources, or is in any of the given
    categories. Different filters compose: when several are supplied, the
    result is their intersection. An unknown id matches nothing.

    Definitions are grouped by source, with sources in the same alphabetical
    order as `GET /triggers/sources`; within a source they keep the order the
    source declares them in.

    Args:
        source_id (list[UUID] | None | Unset): Only definitions of these sources, as listed by
            `GET /triggers/sources` (repeat the parameter for multiple)
        category_id (list[UUID] | None | Unset): Only definitions in any of these categories, as
            listed under a source by `GET /triggers/sources` (repeat the parameter for multiple)
        search (None | str | Unset): Case-insensitive text the definition's label or description
            must contain

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | TriggerDefinitionListResponseSchema]
    """

    kwargs = _get_kwargs(
        source_id=source_id,
        category_id=category_id,
        search=search,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    source_id: list[UUID] | None | Unset = UNSET,
    category_id: list[UUID] | None | Unset = UNSET,
    search: None | str | Unset = UNSET,
) -> Any | TriggerDefinitionListResponseSchema | None:
    """List trigger definitions

     List the trigger definitions available for new triggers, optionally filtered.

    Filter by `source_id` and `category_id` (from `GET /triggers/sources`) and
    by `search`, a case-insensitive match on the label or description. Repeat
    `source_id` or `category_id` to select several: a definition matches when
    it belongs to any of the given sources, or is in any of the given
    categories. Different filters compose: when several are supplied, the
    result is their intersection. An unknown id matches nothing.

    Definitions are grouped by source, with sources in the same alphabetical
    order as `GET /triggers/sources`; within a source they keep the order the
    source declares them in.

    Args:
        source_id (list[UUID] | None | Unset): Only definitions of these sources, as listed by
            `GET /triggers/sources` (repeat the parameter for multiple)
        category_id (list[UUID] | None | Unset): Only definitions in any of these categories, as
            listed under a source by `GET /triggers/sources` (repeat the parameter for multiple)
        search (None | str | Unset): Case-insensitive text the definition's label or description
            must contain

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | TriggerDefinitionListResponseSchema
    """

    return (
        await asyncio_detailed(
            client=client,
            source_id=source_id,
            category_id=category_id,
            search=search,
        )
    ).parsed
