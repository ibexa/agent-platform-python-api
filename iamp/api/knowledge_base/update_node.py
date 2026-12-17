from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.knowledge_node_response_schema import KnowledgeNodeResponseSchema
from ...models.update_node_payload_schema import UpdateNodePayloadSchema
from ...types import Response


def _get_kwargs(
    node_id: int,
    *,
    body: UpdateNodePayloadSchema,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/api/v1/knowledge-base/nodes/{node_id}".format(
            node_id=quote(str(node_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | KnowledgeNodeResponseSchema | None:
    if response.status_code == 200:
        response_200 = KnowledgeNodeResponseSchema.from_dict(response.json())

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
) -> Response[Any | KnowledgeNodeResponseSchema]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    node_id: int,
    *,
    client: AuthenticatedClient,
    body: UpdateNodePayloadSchema,
) -> Response[Any | KnowledgeNodeResponseSchema]:
    """Update knowledge base node

     Update a knowledge-base node's own attributes in the caller's organisation.

    Only the node's name, summary and metadata are mutable here; tree position is
    changed via move and the document body via the document-content endpoint.
    Fields are applied with PATCH semantics: an omitted field is left unchanged,
    and a `null` summary or `metadata` clears it. A provided `metadata` replaces
    the stored object wholesale rather than merging into it. 404 if the node does
    not exist in the caller's organisation.

    Args:
        node_id (int):
        body (UpdateNodePayloadSchema): Request schema for a node's own attributes (not the
            document body).

            PATCH semantics: an omitted field is left unchanged. A `null` summary or
            `metadata` clears it; `name` cannot be nulled (a node always has one) — omit
            it instead. At least one field must be present, so a payload that would change
            nothing is rejected rather than silently bumping the audit stamps.

            `None` therefore means two different things in this schema — the default for a
            field the client omitted, and an explicit "clear it" — and only
            `model_fields_set` separates them. `to_dto` is what resolves that ambiguity, so
            the two readings never escape this class.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | KnowledgeNodeResponseSchema]
    """

    kwargs = _get_kwargs(
        node_id=node_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    node_id: int,
    *,
    client: AuthenticatedClient,
    body: UpdateNodePayloadSchema,
) -> Any | KnowledgeNodeResponseSchema | None:
    """Update knowledge base node

     Update a knowledge-base node's own attributes in the caller's organisation.

    Only the node's name, summary and metadata are mutable here; tree position is
    changed via move and the document body via the document-content endpoint.
    Fields are applied with PATCH semantics: an omitted field is left unchanged,
    and a `null` summary or `metadata` clears it. A provided `metadata` replaces
    the stored object wholesale rather than merging into it. 404 if the node does
    not exist in the caller's organisation.

    Args:
        node_id (int):
        body (UpdateNodePayloadSchema): Request schema for a node's own attributes (not the
            document body).

            PATCH semantics: an omitted field is left unchanged. A `null` summary or
            `metadata` clears it; `name` cannot be nulled (a node always has one) — omit
            it instead. At least one field must be present, so a payload that would change
            nothing is rejected rather than silently bumping the audit stamps.

            `None` therefore means two different things in this schema — the default for a
            field the client omitted, and an explicit "clear it" — and only
            `model_fields_set` separates them. `to_dto` is what resolves that ambiguity, so
            the two readings never escape this class.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | KnowledgeNodeResponseSchema
    """

    return sync_detailed(
        node_id=node_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    node_id: int,
    *,
    client: AuthenticatedClient,
    body: UpdateNodePayloadSchema,
) -> Response[Any | KnowledgeNodeResponseSchema]:
    """Update knowledge base node

     Update a knowledge-base node's own attributes in the caller's organisation.

    Only the node's name, summary and metadata are mutable here; tree position is
    changed via move and the document body via the document-content endpoint.
    Fields are applied with PATCH semantics: an omitted field is left unchanged,
    and a `null` summary or `metadata` clears it. A provided `metadata` replaces
    the stored object wholesale rather than merging into it. 404 if the node does
    not exist in the caller's organisation.

    Args:
        node_id (int):
        body (UpdateNodePayloadSchema): Request schema for a node's own attributes (not the
            document body).

            PATCH semantics: an omitted field is left unchanged. A `null` summary or
            `metadata` clears it; `name` cannot be nulled (a node always has one) — omit
            it instead. At least one field must be present, so a payload that would change
            nothing is rejected rather than silently bumping the audit stamps.

            `None` therefore means two different things in this schema — the default for a
            field the client omitted, and an explicit "clear it" — and only
            `model_fields_set` separates them. `to_dto` is what resolves that ambiguity, so
            the two readings never escape this class.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | KnowledgeNodeResponseSchema]
    """

    kwargs = _get_kwargs(
        node_id=node_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    node_id: int,
    *,
    client: AuthenticatedClient,
    body: UpdateNodePayloadSchema,
) -> Any | KnowledgeNodeResponseSchema | None:
    """Update knowledge base node

     Update a knowledge-base node's own attributes in the caller's organisation.

    Only the node's name, summary and metadata are mutable here; tree position is
    changed via move and the document body via the document-content endpoint.
    Fields are applied with PATCH semantics: an omitted field is left unchanged,
    and a `null` summary or `metadata` clears it. A provided `metadata` replaces
    the stored object wholesale rather than merging into it. 404 if the node does
    not exist in the caller's organisation.

    Args:
        node_id (int):
        body (UpdateNodePayloadSchema): Request schema for a node's own attributes (not the
            document body).

            PATCH semantics: an omitted field is left unchanged. A `null` summary or
            `metadata` clears it; `name` cannot be nulled (a node always has one) — omit
            it instead. At least one field must be present, so a payload that would change
            nothing is rejected rather than silently bumping the audit stamps.

            `None` therefore means two different things in this schema — the default for a
            field the client omitted, and an explicit "clear it" — and only
            `model_fields_set` separates them. `to_dto` is what resolves that ambiguity, so
            the two readings never escape this class.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | KnowledgeNodeResponseSchema
    """

    return (
        await asyncio_detailed(
            node_id=node_id,
            client=client,
            body=body,
        )
    ).parsed
