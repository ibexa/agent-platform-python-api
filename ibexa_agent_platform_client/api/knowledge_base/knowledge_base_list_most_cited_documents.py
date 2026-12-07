from http import HTTPStatus
from typing import Any, cast

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.knowledge_node_list_response_schema import (
    KnowledgeNodeListResponseSchema,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    limit: int | Unset = 10,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["limit"] = limit

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/knowledge-base/nodes/most-cited",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | KnowledgeNodeListResponseSchema | None:
    if response.status_code == 200:
        response_200 = KnowledgeNodeListResponseSchema.from_dict(response.json())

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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Any | KnowledgeNodeListResponseSchema]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    limit: int | Unset = 10,
) -> Response[Any | KnowledgeNodeListResponseSchema]:
    """List Most Cited Documents

     List the organisation's most-cited documents, highest first.

    Ranks documents only — folders never appear, since a folder's count is a
    rollup over its subtree rather than something it earned itself. Ties break
    by name (case-insensitive), then id, so repeated calls return the same
    order. `limit` defaults to 10.

    Args:
        limit (int | Unset): Maximum number of documents to return, most-cited first. Default: 10.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | KnowledgeNodeListResponseSchema]
    """

    kwargs = _get_kwargs(
        limit=limit,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    limit: int | Unset = 10,
) -> Any | KnowledgeNodeListResponseSchema | None:
    """List Most Cited Documents

     List the organisation's most-cited documents, highest first.

    Ranks documents only — folders never appear, since a folder's count is a
    rollup over its subtree rather than something it earned itself. Ties break
    by name (case-insensitive), then id, so repeated calls return the same
    order. `limit` defaults to 10.

    Args:
        limit (int | Unset): Maximum number of documents to return, most-cited first. Default: 10.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | KnowledgeNodeListResponseSchema
    """

    return sync_detailed(
        client=client,
        limit=limit,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    limit: int | Unset = 10,
) -> Response[Any | KnowledgeNodeListResponseSchema]:
    """List Most Cited Documents

     List the organisation's most-cited documents, highest first.

    Ranks documents only — folders never appear, since a folder's count is a
    rollup over its subtree rather than something it earned itself. Ties break
    by name (case-insensitive), then id, so repeated calls return the same
    order. `limit` defaults to 10.

    Args:
        limit (int | Unset): Maximum number of documents to return, most-cited first. Default: 10.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | KnowledgeNodeListResponseSchema]
    """

    kwargs = _get_kwargs(
        limit=limit,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    limit: int | Unset = 10,
) -> Any | KnowledgeNodeListResponseSchema | None:
    """List Most Cited Documents

     List the organisation's most-cited documents, highest first.

    Ranks documents only — folders never appear, since a folder's count is a
    rollup over its subtree rather than something it earned itself. Ties break
    by name (case-insensitive), then id, so repeated calls return the same
    order. `limit` defaults to 10.

    Args:
        limit (int | Unset): Maximum number of documents to return, most-cited first. Default: 10.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | KnowledgeNodeListResponseSchema
    """

    return (
        await asyncio_detailed(
            client=client,
            limit=limit,
        )
    ).parsed
