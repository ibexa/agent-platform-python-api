from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.knowledge_document_version_response_schema import (
    KnowledgeDocumentVersionResponseSchema,
)
from ...types import Response


def _get_kwargs(
    node_id: int,
    version_id: int,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/knowledge-base/nodes/{node_id}/versions/{version_id}/publish".format(
            node_id=quote(str(node_id), safe=""),
            version_id=quote(str(version_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | KnowledgeDocumentVersionResponseSchema | None:
    if response.status_code == 202:
        response_202 = KnowledgeDocumentVersionResponseSchema.from_dict(response.json())

        return response_202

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
) -> Response[Any | KnowledgeDocumentVersionResponseSchema]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    node_id: int,
    version_id: int,
    *,
    client: AuthenticatedClient,
) -> Response[Any | KnowledgeDocumentVersionResponseSchema]:
    """Publish Document Version

     Publish a document's draft version, making it the live version.

    Edit-locks the draft and enqueues a background job that embeds the content
    and then atomically flips the document's live pointer — so retrieval never
    sees a half-built version. Returns immediately with the version in its
    `publishing` state; poll `GET /nodes/{node_id}/versions` for `embedding_status`
    to progress. 400 if the version is not an editable draft; 404 if the node or
    version does not exist in the caller's organisation.

    Args:
        node_id (int):
        version_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | KnowledgeDocumentVersionResponseSchema]
    """

    kwargs = _get_kwargs(
        node_id=node_id,
        version_id=version_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    node_id: int,
    version_id: int,
    *,
    client: AuthenticatedClient,
) -> Any | KnowledgeDocumentVersionResponseSchema | None:
    """Publish Document Version

     Publish a document's draft version, making it the live version.

    Edit-locks the draft and enqueues a background job that embeds the content
    and then atomically flips the document's live pointer — so retrieval never
    sees a half-built version. Returns immediately with the version in its
    `publishing` state; poll `GET /nodes/{node_id}/versions` for `embedding_status`
    to progress. 400 if the version is not an editable draft; 404 if the node or
    version does not exist in the caller's organisation.

    Args:
        node_id (int):
        version_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | KnowledgeDocumentVersionResponseSchema
    """

    return sync_detailed(
        node_id=node_id,
        version_id=version_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    node_id: int,
    version_id: int,
    *,
    client: AuthenticatedClient,
) -> Response[Any | KnowledgeDocumentVersionResponseSchema]:
    """Publish Document Version

     Publish a document's draft version, making it the live version.

    Edit-locks the draft and enqueues a background job that embeds the content
    and then atomically flips the document's live pointer — so retrieval never
    sees a half-built version. Returns immediately with the version in its
    `publishing` state; poll `GET /nodes/{node_id}/versions` for `embedding_status`
    to progress. 400 if the version is not an editable draft; 404 if the node or
    version does not exist in the caller's organisation.

    Args:
        node_id (int):
        version_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | KnowledgeDocumentVersionResponseSchema]
    """

    kwargs = _get_kwargs(
        node_id=node_id,
        version_id=version_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    node_id: int,
    version_id: int,
    *,
    client: AuthenticatedClient,
) -> Any | KnowledgeDocumentVersionResponseSchema | None:
    """Publish Document Version

     Publish a document's draft version, making it the live version.

    Edit-locks the draft and enqueues a background job that embeds the content
    and then atomically flips the document's live pointer — so retrieval never
    sees a half-built version. Returns immediately with the version in its
    `publishing` state; poll `GET /nodes/{node_id}/versions` for `embedding_status`
    to progress. 400 if the version is not an editable draft; 404 if the node or
    version does not exist in the caller's organisation.

    Args:
        node_id (int):
        version_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | KnowledgeDocumentVersionResponseSchema
    """

    return (
        await asyncio_detailed(
            node_id=node_id,
            version_id=version_id,
            client=client,
        )
    ).parsed
