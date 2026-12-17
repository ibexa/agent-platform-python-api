from http import HTTPStatus
from typing import Any, cast

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.knowledge_node_sort_field import KnowledgeNodeSortField
from ...models.knowledge_node_tree_response_schema import (
    KnowledgeNodeTreeResponseSchema,
)
from ...models.sort_direction import SortDirection
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    sort_by: KnowledgeNodeSortField | Unset = UNSET,
    sort_order: SortDirection | Unset = UNSET,
    root_id: int | None | Unset = UNSET,
    search: None | str | Unset = UNSET,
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

    json_root_id: int | None | Unset
    if isinstance(root_id, Unset):
        json_root_id = UNSET
    else:
        json_root_id = root_id
    params["root_id"] = json_root_id

    json_search: None | str | Unset
    if isinstance(search, Unset):
        json_search = UNSET
    else:
        json_search = search
    params["search"] = json_search

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/knowledge-base/nodes/tree",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | list[KnowledgeNodeTreeResponseSchema] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = KnowledgeNodeTreeResponseSchema.from_dict(
                response_200_item_data
            )

            response_200.append(response_200_item)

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

    if response.status_code == 404:
        response_404 = cast(Any, None)
        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Any | list[KnowledgeNodeTreeResponseSchema]]:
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
    root_id: int | None | Unset = UNSET,
    search: None | str | Unset = UNSET,
) -> Response[Any | list[KnowledgeNodeTreeResponseSchema]]:
    """Get knowledge base node tree

     List the node hierarchy for the caller's organisation as a nested forest.

    With `root_id`, returns that node's subtree (404 if it does not exist in
    the caller's organisation); otherwise the whole organisation tree. Siblings
    are ordered by type (folders before documents), then by name A-Z, unless
    `sort_by=citations` reorders every level by citation count instead. This is a
    structure view: nodes carry neither a document body nor their `metadata` —
    read those per node from the document and get-node endpoints.

    With `search` (at least 3 characters, 400 below that), the tree keeps only
    nodes whose name contains it (case-insensitive substring), the ancestors
    leading to them, and — for a folder that matched — its whole subtree.
    `children: []` always means a node with no children, filter or not. The
    filters compose: with both, only matches inside `root_id`'s subtree are
    returned.

    `citation_count` is how often agents have read a document; for a folder it
    is the sum over its whole subtree, and it is unaffected by `search` — a
    folder reports everything it contains, not just what the filter kept.

    Args:
        sort_by (KnowledgeNodeSortField | Unset): What a node listing is ordered by.

            `NAME` is the default and means the tree's natural reading order: folders
            before documents, then name A-Z. `CITATIONS` orders by how often agents have
            read a node's documents, which deliberately drops the folders-first grouping
            (see `SortDirection`) — ranking by usage is pointless if containers and
            leaves are ranked in separate blocks.
        sort_order (SortDirection | Unset): Ascending or descending order for a sorted listing.
        root_id (int | None | Unset): Return only this node's subtree instead of the whole tree
        search (None | str | Unset): Keep nodes whose name contains this value (case-insensitive
            substring), plus their ancestors; if a folder matches, its whole subtree is included

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | list[KnowledgeNodeTreeResponseSchema]]
    """

    kwargs = _get_kwargs(
        sort_by=sort_by,
        sort_order=sort_order,
        root_id=root_id,
        search=search,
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
    root_id: int | None | Unset = UNSET,
    search: None | str | Unset = UNSET,
) -> Any | list[KnowledgeNodeTreeResponseSchema] | None:
    """Get knowledge base node tree

     List the node hierarchy for the caller's organisation as a nested forest.

    With `root_id`, returns that node's subtree (404 if it does not exist in
    the caller's organisation); otherwise the whole organisation tree. Siblings
    are ordered by type (folders before documents), then by name A-Z, unless
    `sort_by=citations` reorders every level by citation count instead. This is a
    structure view: nodes carry neither a document body nor their `metadata` —
    read those per node from the document and get-node endpoints.

    With `search` (at least 3 characters, 400 below that), the tree keeps only
    nodes whose name contains it (case-insensitive substring), the ancestors
    leading to them, and — for a folder that matched — its whole subtree.
    `children: []` always means a node with no children, filter or not. The
    filters compose: with both, only matches inside `root_id`'s subtree are
    returned.

    `citation_count` is how often agents have read a document; for a folder it
    is the sum over its whole subtree, and it is unaffected by `search` — a
    folder reports everything it contains, not just what the filter kept.

    Args:
        sort_by (KnowledgeNodeSortField | Unset): What a node listing is ordered by.

            `NAME` is the default and means the tree's natural reading order: folders
            before documents, then name A-Z. `CITATIONS` orders by how often agents have
            read a node's documents, which deliberately drops the folders-first grouping
            (see `SortDirection`) — ranking by usage is pointless if containers and
            leaves are ranked in separate blocks.
        sort_order (SortDirection | Unset): Ascending or descending order for a sorted listing.
        root_id (int | None | Unset): Return only this node's subtree instead of the whole tree
        search (None | str | Unset): Keep nodes whose name contains this value (case-insensitive
            substring), plus their ancestors; if a folder matches, its whole subtree is included

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | list[KnowledgeNodeTreeResponseSchema]
    """

    return sync_detailed(
        client=client,
        sort_by=sort_by,
        sort_order=sort_order,
        root_id=root_id,
        search=search,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    sort_by: KnowledgeNodeSortField | Unset = UNSET,
    sort_order: SortDirection | Unset = UNSET,
    root_id: int | None | Unset = UNSET,
    search: None | str | Unset = UNSET,
) -> Response[Any | list[KnowledgeNodeTreeResponseSchema]]:
    """Get knowledge base node tree

     List the node hierarchy for the caller's organisation as a nested forest.

    With `root_id`, returns that node's subtree (404 if it does not exist in
    the caller's organisation); otherwise the whole organisation tree. Siblings
    are ordered by type (folders before documents), then by name A-Z, unless
    `sort_by=citations` reorders every level by citation count instead. This is a
    structure view: nodes carry neither a document body nor their `metadata` —
    read those per node from the document and get-node endpoints.

    With `search` (at least 3 characters, 400 below that), the tree keeps only
    nodes whose name contains it (case-insensitive substring), the ancestors
    leading to them, and — for a folder that matched — its whole subtree.
    `children: []` always means a node with no children, filter or not. The
    filters compose: with both, only matches inside `root_id`'s subtree are
    returned.

    `citation_count` is how often agents have read a document; for a folder it
    is the sum over its whole subtree, and it is unaffected by `search` — a
    folder reports everything it contains, not just what the filter kept.

    Args:
        sort_by (KnowledgeNodeSortField | Unset): What a node listing is ordered by.

            `NAME` is the default and means the tree's natural reading order: folders
            before documents, then name A-Z. `CITATIONS` orders by how often agents have
            read a node's documents, which deliberately drops the folders-first grouping
            (see `SortDirection`) — ranking by usage is pointless if containers and
            leaves are ranked in separate blocks.
        sort_order (SortDirection | Unset): Ascending or descending order for a sorted listing.
        root_id (int | None | Unset): Return only this node's subtree instead of the whole tree
        search (None | str | Unset): Keep nodes whose name contains this value (case-insensitive
            substring), plus their ancestors; if a folder matches, its whole subtree is included

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | list[KnowledgeNodeTreeResponseSchema]]
    """

    kwargs = _get_kwargs(
        sort_by=sort_by,
        sort_order=sort_order,
        root_id=root_id,
        search=search,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    sort_by: KnowledgeNodeSortField | Unset = UNSET,
    sort_order: SortDirection | Unset = UNSET,
    root_id: int | None | Unset = UNSET,
    search: None | str | Unset = UNSET,
) -> Any | list[KnowledgeNodeTreeResponseSchema] | None:
    """Get knowledge base node tree

     List the node hierarchy for the caller's organisation as a nested forest.

    With `root_id`, returns that node's subtree (404 if it does not exist in
    the caller's organisation); otherwise the whole organisation tree. Siblings
    are ordered by type (folders before documents), then by name A-Z, unless
    `sort_by=citations` reorders every level by citation count instead. This is a
    structure view: nodes carry neither a document body nor their `metadata` —
    read those per node from the document and get-node endpoints.

    With `search` (at least 3 characters, 400 below that), the tree keeps only
    nodes whose name contains it (case-insensitive substring), the ancestors
    leading to them, and — for a folder that matched — its whole subtree.
    `children: []` always means a node with no children, filter or not. The
    filters compose: with both, only matches inside `root_id`'s subtree are
    returned.

    `citation_count` is how often agents have read a document; for a folder it
    is the sum over its whole subtree, and it is unaffected by `search` — a
    folder reports everything it contains, not just what the filter kept.

    Args:
        sort_by (KnowledgeNodeSortField | Unset): What a node listing is ordered by.

            `NAME` is the default and means the tree's natural reading order: folders
            before documents, then name A-Z. `CITATIONS` orders by how often agents have
            read a node's documents, which deliberately drops the folders-first grouping
            (see `SortDirection`) — ranking by usage is pointless if containers and
            leaves are ranked in separate blocks.
        sort_order (SortDirection | Unset): Ascending or descending order for a sorted listing.
        root_id (int | None | Unset): Return only this node's subtree instead of the whole tree
        search (None | str | Unset): Keep nodes whose name contains this value (case-insensitive
            substring), plus their ancestors; if a folder matches, its whole subtree is included

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | list[KnowledgeNodeTreeResponseSchema]
    """

    return (
        await asyncio_detailed(
            client=client,
            sort_by=sort_by,
            sort_order=sort_order,
            root_id=root_id,
            search=search,
        )
    ).parsed
