from http import HTTPStatus
from typing import Any, cast

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.knowledge_node_list_response_schema import (
    KnowledgeNodeListResponseSchema,
)
from ...models.knowledge_node_sort_field import KnowledgeNodeSortField
from ...models.sort_direction import SortDirection
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    sort_by: KnowledgeNodeSortField | Unset = UNSET,
    sort_order: SortDirection | Unset = UNSET,
    parent_id: int | None | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_sort_by: str | Unset = UNSET
    if not isinstance(sort_by, Unset):
        json_sort_by = sort_by.value

    params["sort_by"] = json_sort_by

    json_sort_order: str | Unset = UNSET
    if not isinstance(sort_order, Unset):
        json_sort_order = sort_order.value

    params["sort_order"] = json_sort_order

    json_parent_id: int | None | Unset
    if isinstance(parent_id, Unset):
        json_parent_id = UNSET
    else:
        json_parent_id = parent_id
    params["parent_id"] = json_parent_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/knowledge-base/nodes",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | KnowledgeNodeListResponseSchema | None:
    if response.status_code == 200:
        response_200 = KnowledgeNodeListResponseSchema.from_dict(response.json())

        return response_200

    if response.status_code == 401:
        response_401 = cast(Any, None)
        return response_401

    if response.status_code == 403:
        response_403 = cast(Any, None)
        return response_403

    if response.status_code == 404:
        response_404 = cast(Any, None)
        return response_404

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
    sort_by: KnowledgeNodeSortField | Unset = UNSET,
    sort_order: SortDirection | Unset = UNSET,
    parent_id: int | None | Unset = UNSET,
) -> Response[Any | KnowledgeNodeListResponseSchema]:
    """List knowledge base nodes

     List a node's direct children, or the organisation's roots.

    Omit `parent_id` for the top-level (root) nodes; pass `parent_id` to list a
    node's direct children (404 if that node does not exist in the caller's
    organisation). Nodes are ordered by type (folders before documents), then by
    name A-Z, unless `sort_by=citations` ranks them by citation count instead.
    Use `GET /nodes/tree` for the full nested hierarchy. Nodes carry no document
    body.

    `citation_count` is how often agents have read a document; for a folder it is
    the sum over its whole subtree.

    Args:
        sort_by (KnowledgeNodeSortField | Unset): What a node listing is ordered by.

            `NAME` is the default and means the tree's natural reading order: folders
            before documents, then name A-Z. `CITATIONS` orders by how often agents have
            read a node's documents, which deliberately drops the folders-first grouping
            (see `SortDirection`) — ranking by usage is pointless if containers and
            leaves are ranked in separate blocks.
        sort_order (SortDirection | Unset): Ascending or descending order for a sorted listing.
        parent_id (int | None | Unset): List this node's direct children; omit for the
            organisation's roots

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | KnowledgeNodeListResponseSchema]
    """

    kwargs = _get_kwargs(
        sort_by=sort_by,
        sort_order=sort_order,
        parent_id=parent_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    sort_by: KnowledgeNodeSortField | Unset = UNSET,
    sort_order: SortDirection | Unset = UNSET,
    parent_id: int | None | Unset = UNSET,
) -> Any | KnowledgeNodeListResponseSchema | None:
    """List knowledge base nodes

     List a node's direct children, or the organisation's roots.

    Omit `parent_id` for the top-level (root) nodes; pass `parent_id` to list a
    node's direct children (404 if that node does not exist in the caller's
    organisation). Nodes are ordered by type (folders before documents), then by
    name A-Z, unless `sort_by=citations` ranks them by citation count instead.
    Use `GET /nodes/tree` for the full nested hierarchy. Nodes carry no document
    body.

    `citation_count` is how often agents have read a document; for a folder it is
    the sum over its whole subtree.

    Args:
        sort_by (KnowledgeNodeSortField | Unset): What a node listing is ordered by.

            `NAME` is the default and means the tree's natural reading order: folders
            before documents, then name A-Z. `CITATIONS` orders by how often agents have
            read a node's documents, which deliberately drops the folders-first grouping
            (see `SortDirection`) — ranking by usage is pointless if containers and
            leaves are ranked in separate blocks.
        sort_order (SortDirection | Unset): Ascending or descending order for a sorted listing.
        parent_id (int | None | Unset): List this node's direct children; omit for the
            organisation's roots

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | KnowledgeNodeListResponseSchema
    """

    return sync_detailed(
        client=client,
        sort_by=sort_by,
        sort_order=sort_order,
        parent_id=parent_id,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    sort_by: KnowledgeNodeSortField | Unset = UNSET,
    sort_order: SortDirection | Unset = UNSET,
    parent_id: int | None | Unset = UNSET,
) -> Response[Any | KnowledgeNodeListResponseSchema]:
    """List knowledge base nodes

     List a node's direct children, or the organisation's roots.

    Omit `parent_id` for the top-level (root) nodes; pass `parent_id` to list a
    node's direct children (404 if that node does not exist in the caller's
    organisation). Nodes are ordered by type (folders before documents), then by
    name A-Z, unless `sort_by=citations` ranks them by citation count instead.
    Use `GET /nodes/tree` for the full nested hierarchy. Nodes carry no document
    body.

    `citation_count` is how often agents have read a document; for a folder it is
    the sum over its whole subtree.

    Args:
        sort_by (KnowledgeNodeSortField | Unset): What a node listing is ordered by.

            `NAME` is the default and means the tree's natural reading order: folders
            before documents, then name A-Z. `CITATIONS` orders by how often agents have
            read a node's documents, which deliberately drops the folders-first grouping
            (see `SortDirection`) — ranking by usage is pointless if containers and
            leaves are ranked in separate blocks.
        sort_order (SortDirection | Unset): Ascending or descending order for a sorted listing.
        parent_id (int | None | Unset): List this node's direct children; omit for the
            organisation's roots

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | KnowledgeNodeListResponseSchema]
    """

    kwargs = _get_kwargs(
        sort_by=sort_by,
        sort_order=sort_order,
        parent_id=parent_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    sort_by: KnowledgeNodeSortField | Unset = UNSET,
    sort_order: SortDirection | Unset = UNSET,
    parent_id: int | None | Unset = UNSET,
) -> Any | KnowledgeNodeListResponseSchema | None:
    """List knowledge base nodes

     List a node's direct children, or the organisation's roots.

    Omit `parent_id` for the top-level (root) nodes; pass `parent_id` to list a
    node's direct children (404 if that node does not exist in the caller's
    organisation). Nodes are ordered by type (folders before documents), then by
    name A-Z, unless `sort_by=citations` ranks them by citation count instead.
    Use `GET /nodes/tree` for the full nested hierarchy. Nodes carry no document
    body.

    `citation_count` is how often agents have read a document; for a folder it is
    the sum over its whole subtree.

    Args:
        sort_by (KnowledgeNodeSortField | Unset): What a node listing is ordered by.

            `NAME` is the default and means the tree's natural reading order: folders
            before documents, then name A-Z. `CITATIONS` orders by how often agents have
            read a node's documents, which deliberately drops the folders-first grouping
            (see `SortDirection`) — ranking by usage is pointless if containers and
            leaves are ranked in separate blocks.
        sort_order (SortDirection | Unset): Ascending or descending order for a sorted listing.
        parent_id (int | None | Unset): List this node's direct children; omit for the
            organisation's roots

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | KnowledgeNodeListResponseSchema
    """

    return (
        await asyncio_detailed(
            client=client,
            sort_by=sort_by,
            sort_order=sort_order,
            parent_id=parent_id,
        )
    ).parsed
