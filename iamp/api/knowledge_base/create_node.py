from http import HTTPStatus
from typing import Any, cast

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.create_node_payload_schema import CreateNodePayloadSchema
from ...models.knowledge_node_response_schema import KnowledgeNodeResponseSchema
from ...types import Response


def _get_kwargs(
    *,
    body: CreateNodePayloadSchema,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/knowledge-base/nodes",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | KnowledgeNodeResponseSchema | None:
    if response.status_code == 201:
        response_201 = KnowledgeNodeResponseSchema.from_dict(response.json())

        return response_201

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
) -> Response[Any | KnowledgeNodeResponseSchema]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: CreateNodePayloadSchema,
) -> Response[Any | KnowledgeNodeResponseSchema]:
    """Create knowledge base node

     Create a knowledge-base node (folder, document or skill) in the caller's org.

    A `document` may carry inline `markdown` or reference an uploaded file
    via `source_file_id`; a `folder` is a structural container. A `skill` is a
    named procedure agents can be given: its first draft takes `description`,
    `tags` and `instructions` (the instructions template when omitted), and it
    reaches agents only once published through
    `POST /nodes/{node_id}/skill/versions/{version_id}/publish`. A skill's
    `name` must be unique among the organisation's skills (400 otherwise).
    Documents and skills are created as drafts. `parent_id` must reference a
    live folder in the caller's organisation (root when null). `summary` is an
    optional free-text summary and `metadata` an optional caller-composed JSON
    object; both may be set on any type.

    Args:
        body (CreateNodePayloadSchema): Request schema for creating a knowledge-base node.

            `markdown` / `source_file_id` apply to `document` nodes and
            `description` / `tags` / `instructions` to `skill` nodes; for any other node
            type they must be omitted (validation fails if provided). `summary` and
            `metadata` apply to every node type. Tenancy comes from the authenticated
            caller, not the payload.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | KnowledgeNodeResponseSchema]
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
    body: CreateNodePayloadSchema,
) -> Any | KnowledgeNodeResponseSchema | None:
    """Create knowledge base node

     Create a knowledge-base node (folder, document or skill) in the caller's org.

    A `document` may carry inline `markdown` or reference an uploaded file
    via `source_file_id`; a `folder` is a structural container. A `skill` is a
    named procedure agents can be given: its first draft takes `description`,
    `tags` and `instructions` (the instructions template when omitted), and it
    reaches agents only once published through
    `POST /nodes/{node_id}/skill/versions/{version_id}/publish`. A skill's
    `name` must be unique among the organisation's skills (400 otherwise).
    Documents and skills are created as drafts. `parent_id` must reference a
    live folder in the caller's organisation (root when null). `summary` is an
    optional free-text summary and `metadata` an optional caller-composed JSON
    object; both may be set on any type.

    Args:
        body (CreateNodePayloadSchema): Request schema for creating a knowledge-base node.

            `markdown` / `source_file_id` apply to `document` nodes and
            `description` / `tags` / `instructions` to `skill` nodes; for any other node
            type they must be omitted (validation fails if provided). `summary` and
            `metadata` apply to every node type. Tenancy comes from the authenticated
            caller, not the payload.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | KnowledgeNodeResponseSchema
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: CreateNodePayloadSchema,
) -> Response[Any | KnowledgeNodeResponseSchema]:
    """Create knowledge base node

     Create a knowledge-base node (folder, document or skill) in the caller's org.

    A `document` may carry inline `markdown` or reference an uploaded file
    via `source_file_id`; a `folder` is a structural container. A `skill` is a
    named procedure agents can be given: its first draft takes `description`,
    `tags` and `instructions` (the instructions template when omitted), and it
    reaches agents only once published through
    `POST /nodes/{node_id}/skill/versions/{version_id}/publish`. A skill's
    `name` must be unique among the organisation's skills (400 otherwise).
    Documents and skills are created as drafts. `parent_id` must reference a
    live folder in the caller's organisation (root when null). `summary` is an
    optional free-text summary and `metadata` an optional caller-composed JSON
    object; both may be set on any type.

    Args:
        body (CreateNodePayloadSchema): Request schema for creating a knowledge-base node.

            `markdown` / `source_file_id` apply to `document` nodes and
            `description` / `tags` / `instructions` to `skill` nodes; for any other node
            type they must be omitted (validation fails if provided). `summary` and
            `metadata` apply to every node type. Tenancy comes from the authenticated
            caller, not the payload.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | KnowledgeNodeResponseSchema]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: CreateNodePayloadSchema,
) -> Any | KnowledgeNodeResponseSchema | None:
    """Create knowledge base node

     Create a knowledge-base node (folder, document or skill) in the caller's org.

    A `document` may carry inline `markdown` or reference an uploaded file
    via `source_file_id`; a `folder` is a structural container. A `skill` is a
    named procedure agents can be given: its first draft takes `description`,
    `tags` and `instructions` (the instructions template when omitted), and it
    reaches agents only once published through
    `POST /nodes/{node_id}/skill/versions/{version_id}/publish`. A skill's
    `name` must be unique among the organisation's skills (400 otherwise).
    Documents and skills are created as drafts. `parent_id` must reference a
    live folder in the caller's organisation (root when null). `summary` is an
    optional free-text summary and `metadata` an optional caller-composed JSON
    object; both may be set on any type.

    Args:
        body (CreateNodePayloadSchema): Request schema for creating a knowledge-base node.

            `markdown` / `source_file_id` apply to `document` nodes and
            `description` / `tags` / `instructions` to `skill` nodes; for any other node
            type they must be omitted (validation fails if provided). `summary` and
            `metadata` apply to every node type. Tenancy comes from the authenticated
            caller, not the payload.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | KnowledgeNodeResponseSchema
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
