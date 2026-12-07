from http import HTTPStatus
from typing import Any, cast

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.body_knowledge_base_create_document_from_file import (
    BodyKnowledgeBaseCreateDocumentFromFile,
)
from ...models.knowledge_node_response_schema import KnowledgeNodeResponseSchema
from ...types import Response


def _get_kwargs(
    *,
    body: BodyKnowledgeBaseCreateDocumentFromFile,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/knowledge-base/nodes/upload",
    }

    _kwargs["files"] = body.to_multipart()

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

    if response.status_code == 413:
        response_413 = cast(Any, None)
        return response_413

    if response.status_code == 415:
        response_415 = cast(Any, None)
        return response_415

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
    body: BodyKnowledgeBaseCreateDocumentFromFile,
) -> Response[Any | KnowledgeNodeResponseSchema]:
    """Create Document From File

     Create a document node from an uploaded file in the caller's org.

    The raw file is stored and converted to Markdown by a background task; the
    document is returned immediately with an empty body and parse status
    `pending`. Poll `GET /nodes/{node_id}/document` for the converted content and
    final status. `parent_id` must reference a live folder (root when omitted);
    `name` defaults to the uploaded filename; `summary` is an optional free-text
    summary of the document. 413 if the file is too large, 415 if its type cannot
    be converted.

    A node's `metadata` is not settable here: this request is `multipart/form-data`,
    whose fields are flat text, so a JSON object could only travel as an encoded
    string. Set it with `PATCH /nodes/{node_id}` once the document exists.

    Args:
        body (BodyKnowledgeBaseCreateDocumentFromFile):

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
    body: BodyKnowledgeBaseCreateDocumentFromFile,
) -> Any | KnowledgeNodeResponseSchema | None:
    """Create Document From File

     Create a document node from an uploaded file in the caller's org.

    The raw file is stored and converted to Markdown by a background task; the
    document is returned immediately with an empty body and parse status
    `pending`. Poll `GET /nodes/{node_id}/document` for the converted content and
    final status. `parent_id` must reference a live folder (root when omitted);
    `name` defaults to the uploaded filename; `summary` is an optional free-text
    summary of the document. 413 if the file is too large, 415 if its type cannot
    be converted.

    A node's `metadata` is not settable here: this request is `multipart/form-data`,
    whose fields are flat text, so a JSON object could only travel as an encoded
    string. Set it with `PATCH /nodes/{node_id}` once the document exists.

    Args:
        body (BodyKnowledgeBaseCreateDocumentFromFile):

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
    body: BodyKnowledgeBaseCreateDocumentFromFile,
) -> Response[Any | KnowledgeNodeResponseSchema]:
    """Create Document From File

     Create a document node from an uploaded file in the caller's org.

    The raw file is stored and converted to Markdown by a background task; the
    document is returned immediately with an empty body and parse status
    `pending`. Poll `GET /nodes/{node_id}/document` for the converted content and
    final status. `parent_id` must reference a live folder (root when omitted);
    `name` defaults to the uploaded filename; `summary` is an optional free-text
    summary of the document. 413 if the file is too large, 415 if its type cannot
    be converted.

    A node's `metadata` is not settable here: this request is `multipart/form-data`,
    whose fields are flat text, so a JSON object could only travel as an encoded
    string. Set it with `PATCH /nodes/{node_id}` once the document exists.

    Args:
        body (BodyKnowledgeBaseCreateDocumentFromFile):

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
    body: BodyKnowledgeBaseCreateDocumentFromFile,
) -> Any | KnowledgeNodeResponseSchema | None:
    """Create Document From File

     Create a document node from an uploaded file in the caller's org.

    The raw file is stored and converted to Markdown by a background task; the
    document is returned immediately with an empty body and parse status
    `pending`. Poll `GET /nodes/{node_id}/document` for the converted content and
    final status. `parent_id` must reference a live folder (root when omitted);
    `name` defaults to the uploaded filename; `summary` is an optional free-text
    summary of the document. 413 if the file is too large, 415 if its type cannot
    be converted.

    A node's `metadata` is not settable here: this request is `multipart/form-data`,
    whose fields are flat text, so a JSON object could only travel as an encoded
    string. Set it with `PATCH /nodes/{node_id}` once the document exists.

    Args:
        body (BodyKnowledgeBaseCreateDocumentFromFile):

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
