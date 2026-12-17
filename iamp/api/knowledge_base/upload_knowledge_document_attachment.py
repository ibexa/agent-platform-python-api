from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.body_knowledge_base_upload_knowledge_document_attachment import (
    BodyKnowledgeBaseUploadKnowledgeDocumentAttachment,
)
from ...models.knowledge_document_attachment_response_schema import (
    KnowledgeDocumentAttachmentResponseSchema,
)
from ...types import Response


def _get_kwargs(
    node_id: int,
    *,
    body: BodyKnowledgeBaseUploadKnowledgeDocumentAttachment,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/knowledge-base/nodes/{node_id}/attachments".format(
            node_id=quote(str(node_id), safe=""),
        ),
    }

    _kwargs["files"] = body.to_multipart()

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | KnowledgeDocumentAttachmentResponseSchema | None:
    if response.status_code == 201:
        response_201 = KnowledgeDocumentAttachmentResponseSchema.from_dict(
            response.json()
        )

        return response_201

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 401:
        response_401 = cast(Any, None)
        return response_401

    if response.status_code == 404:
        response_404 = cast(Any, None)
        return response_404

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
) -> Response[Any | KnowledgeDocumentAttachmentResponseSchema]:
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
    body: BodyKnowledgeBaseUploadKnowledgeDocumentAttachment,
) -> Response[Any | KnowledgeDocumentAttachmentResponseSchema]:
    """Upload knowledge node attachment

     Attach an image or file to a document or skill.

    Upload as `multipart/form-data` with a single `file` field. The attachment
    belongs to the node, not to a version, so uploading stages no draft and
    changes nothing that is live. Reference it afterwards as `attachment:<id>`
    from the document's Markdown or the skill's instructions and save; a
    reference to an attachment the node does not have is rejected with 400.
    Agents using a published skill can read the attachments its instructions
    reference.

    Accepted types: images (JPEG, PNG, GIF, WebP) plus PDF, Word, Excel and text
    files. An image is decoded to check it is valid and is stored under the type
    read from its bytes. 400 if the node is a folder or the image is corrupt;
    404 if the document or skill does not exist in the caller's organisation;
    413 if the file exceeds the upload limit (10 MB, or 5 MB for an image); 415
    for any other type.

    Args:
        node_id (int):
        body (BodyKnowledgeBaseUploadKnowledgeDocumentAttachment):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | KnowledgeDocumentAttachmentResponseSchema]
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
    body: BodyKnowledgeBaseUploadKnowledgeDocumentAttachment,
) -> Any | KnowledgeDocumentAttachmentResponseSchema | None:
    """Upload knowledge node attachment

     Attach an image or file to a document or skill.

    Upload as `multipart/form-data` with a single `file` field. The attachment
    belongs to the node, not to a version, so uploading stages no draft and
    changes nothing that is live. Reference it afterwards as `attachment:<id>`
    from the document's Markdown or the skill's instructions and save; a
    reference to an attachment the node does not have is rejected with 400.
    Agents using a published skill can read the attachments its instructions
    reference.

    Accepted types: images (JPEG, PNG, GIF, WebP) plus PDF, Word, Excel and text
    files. An image is decoded to check it is valid and is stored under the type
    read from its bytes. 400 if the node is a folder or the image is corrupt;
    404 if the document or skill does not exist in the caller's organisation;
    413 if the file exceeds the upload limit (10 MB, or 5 MB for an image); 415
    for any other type.

    Args:
        node_id (int):
        body (BodyKnowledgeBaseUploadKnowledgeDocumentAttachment):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | KnowledgeDocumentAttachmentResponseSchema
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
    body: BodyKnowledgeBaseUploadKnowledgeDocumentAttachment,
) -> Response[Any | KnowledgeDocumentAttachmentResponseSchema]:
    """Upload knowledge node attachment

     Attach an image or file to a document or skill.

    Upload as `multipart/form-data` with a single `file` field. The attachment
    belongs to the node, not to a version, so uploading stages no draft and
    changes nothing that is live. Reference it afterwards as `attachment:<id>`
    from the document's Markdown or the skill's instructions and save; a
    reference to an attachment the node does not have is rejected with 400.
    Agents using a published skill can read the attachments its instructions
    reference.

    Accepted types: images (JPEG, PNG, GIF, WebP) plus PDF, Word, Excel and text
    files. An image is decoded to check it is valid and is stored under the type
    read from its bytes. 400 if the node is a folder or the image is corrupt;
    404 if the document or skill does not exist in the caller's organisation;
    413 if the file exceeds the upload limit (10 MB, or 5 MB for an image); 415
    for any other type.

    Args:
        node_id (int):
        body (BodyKnowledgeBaseUploadKnowledgeDocumentAttachment):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | KnowledgeDocumentAttachmentResponseSchema]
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
    body: BodyKnowledgeBaseUploadKnowledgeDocumentAttachment,
) -> Any | KnowledgeDocumentAttachmentResponseSchema | None:
    """Upload knowledge node attachment

     Attach an image or file to a document or skill.

    Upload as `multipart/form-data` with a single `file` field. The attachment
    belongs to the node, not to a version, so uploading stages no draft and
    changes nothing that is live. Reference it afterwards as `attachment:<id>`
    from the document's Markdown or the skill's instructions and save; a
    reference to an attachment the node does not have is rejected with 400.
    Agents using a published skill can read the attachments its instructions
    reference.

    Accepted types: images (JPEG, PNG, GIF, WebP) plus PDF, Word, Excel and text
    files. An image is decoded to check it is valid and is stored under the type
    read from its bytes. 400 if the node is a folder or the image is corrupt;
    404 if the document or skill does not exist in the caller's organisation;
    413 if the file exceeds the upload limit (10 MB, or 5 MB for an image); 415
    for any other type.

    Args:
        node_id (int):
        body (BodyKnowledgeBaseUploadKnowledgeDocumentAttachment):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | KnowledgeDocumentAttachmentResponseSchema
    """

    return (
        await asyncio_detailed(
            node_id=node_id,
            client=client,
            body=body,
        )
    ).parsed
