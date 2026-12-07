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
        "url": "/api/v1/knowledge-base/nodes/{node_id}/versions/{version_id}/restore".format(
            node_id=quote(str(node_id), safe=""),
            version_id=quote(str(version_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | KnowledgeDocumentVersionResponseSchema | None:
    if response.status_code == 201:
        response_201 = KnowledgeDocumentVersionResponseSchema.from_dict(response.json())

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
    """Restore Document Version As Draft

     Start a new editable draft from a previously-archived version.

    Unlike rollback (which re-publishes the archived snapshot unchanged), this
    mints a fresh draft (the next version number) whose content is copied from the
    archived version, leaving the archived row intact in history — so an old
    version can be revised and then published through the normal draft flow.
    Returns the new draft immediately; nothing is live until it is published.
    400 if the target is not an archived version; 404 if the node or version does
    not exist in the caller's organisation.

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
    """Restore Document Version As Draft

     Start a new editable draft from a previously-archived version.

    Unlike rollback (which re-publishes the archived snapshot unchanged), this
    mints a fresh draft (the next version number) whose content is copied from the
    archived version, leaving the archived row intact in history — so an old
    version can be revised and then published through the normal draft flow.
    Returns the new draft immediately; nothing is live until it is published.
    400 if the target is not an archived version; 404 if the node or version does
    not exist in the caller's organisation.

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
    """Restore Document Version As Draft

     Start a new editable draft from a previously-archived version.

    Unlike rollback (which re-publishes the archived snapshot unchanged), this
    mints a fresh draft (the next version number) whose content is copied from the
    archived version, leaving the archived row intact in history — so an old
    version can be revised and then published through the normal draft flow.
    Returns the new draft immediately; nothing is live until it is published.
    400 if the target is not an archived version; 404 if the node or version does
    not exist in the caller's organisation.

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
    """Restore Document Version As Draft

     Start a new editable draft from a previously-archived version.

    Unlike rollback (which re-publishes the archived snapshot unchanged), this
    mints a fresh draft (the next version number) whose content is copied from the
    archived version, leaving the archived row intact in history — so an old
    version can be revised and then published through the normal draft flow.
    Returns the new draft immediately; nothing is live until it is published.
    400 if the target is not an archived version; 404 if the node or version does
    not exist in the caller's organisation.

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
