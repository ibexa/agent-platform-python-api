from http import HTTPStatus
from typing import Any, cast

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.body_knowledge_base_import_skill import BodyKnowledgeBaseImportSkill
from ...models.knowledge_node_response_schema import KnowledgeNodeResponseSchema
from ...types import Response


def _get_kwargs(
    *,
    body: BodyKnowledgeBaseImportSkill,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/knowledge-base/skills/import",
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
    body: BodyKnowledgeBaseImportSkill,
) -> Response[Any | KnowledgeNodeResponseSchema]:
    """Import skill

     Create a skill from an uploaded `.skill` file.

    The file is a zip of an Agent Skills folder: one top folder holding
    `SKILL.md` and the skill's other files, or those files at the zip's root.
    `SKILL.md` starts with YAML front matter: its `name` names the skill unless
    the `name` field overrides it, `description` becomes the description and
    `metadata.tags` (a comma-separated string or a list) the tags; other
    fields are ignored. The Markdown after the front matter becomes the
    instructions.

    Every other file becomes one of the skill's attachments, checked like an
    upload, and each Markdown link to one (`references/spec.pdf`,
    `./references/spec.pdf`) is rewritten to `attachment:<id>`. The skill's
    first version is an unpublished draft: read it with
    `GET /nodes/{node_id}/skill` and publish it once reviewed. `parent_id`
    must reference a live folder (root when omitted).

    400 for a file that is not a readable package, a package holding a file
    that cannot be attached (the message names them), more files than the
    import limit (100 by default), a file compressed other than stored or
    deflate, an `attachment:<id>` link to a file the package does not hold, a
    name another skill already has, or an invalid name, tags, instructions,
    description or parent. 413 for a package over the import size limit
    unpacked (50 MB by default) or a file in it over the upload limit (10 MB
    by default, images 5 MB).

    Args:
        body (BodyKnowledgeBaseImportSkill):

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
    body: BodyKnowledgeBaseImportSkill,
) -> Any | KnowledgeNodeResponseSchema | None:
    """Import skill

     Create a skill from an uploaded `.skill` file.

    The file is a zip of an Agent Skills folder: one top folder holding
    `SKILL.md` and the skill's other files, or those files at the zip's root.
    `SKILL.md` starts with YAML front matter: its `name` names the skill unless
    the `name` field overrides it, `description` becomes the description and
    `metadata.tags` (a comma-separated string or a list) the tags; other
    fields are ignored. The Markdown after the front matter becomes the
    instructions.

    Every other file becomes one of the skill's attachments, checked like an
    upload, and each Markdown link to one (`references/spec.pdf`,
    `./references/spec.pdf`) is rewritten to `attachment:<id>`. The skill's
    first version is an unpublished draft: read it with
    `GET /nodes/{node_id}/skill` and publish it once reviewed. `parent_id`
    must reference a live folder (root when omitted).

    400 for a file that is not a readable package, a package holding a file
    that cannot be attached (the message names them), more files than the
    import limit (100 by default), a file compressed other than stored or
    deflate, an `attachment:<id>` link to a file the package does not hold, a
    name another skill already has, or an invalid name, tags, instructions,
    description or parent. 413 for a package over the import size limit
    unpacked (50 MB by default) or a file in it over the upload limit (10 MB
    by default, images 5 MB).

    Args:
        body (BodyKnowledgeBaseImportSkill):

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
    body: BodyKnowledgeBaseImportSkill,
) -> Response[Any | KnowledgeNodeResponseSchema]:
    """Import skill

     Create a skill from an uploaded `.skill` file.

    The file is a zip of an Agent Skills folder: one top folder holding
    `SKILL.md` and the skill's other files, or those files at the zip's root.
    `SKILL.md` starts with YAML front matter: its `name` names the skill unless
    the `name` field overrides it, `description` becomes the description and
    `metadata.tags` (a comma-separated string or a list) the tags; other
    fields are ignored. The Markdown after the front matter becomes the
    instructions.

    Every other file becomes one of the skill's attachments, checked like an
    upload, and each Markdown link to one (`references/spec.pdf`,
    `./references/spec.pdf`) is rewritten to `attachment:<id>`. The skill's
    first version is an unpublished draft: read it with
    `GET /nodes/{node_id}/skill` and publish it once reviewed. `parent_id`
    must reference a live folder (root when omitted).

    400 for a file that is not a readable package, a package holding a file
    that cannot be attached (the message names them), more files than the
    import limit (100 by default), a file compressed other than stored or
    deflate, an `attachment:<id>` link to a file the package does not hold, a
    name another skill already has, or an invalid name, tags, instructions,
    description or parent. 413 for a package over the import size limit
    unpacked (50 MB by default) or a file in it over the upload limit (10 MB
    by default, images 5 MB).

    Args:
        body (BodyKnowledgeBaseImportSkill):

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
    body: BodyKnowledgeBaseImportSkill,
) -> Any | KnowledgeNodeResponseSchema | None:
    """Import skill

     Create a skill from an uploaded `.skill` file.

    The file is a zip of an Agent Skills folder: one top folder holding
    `SKILL.md` and the skill's other files, or those files at the zip's root.
    `SKILL.md` starts with YAML front matter: its `name` names the skill unless
    the `name` field overrides it, `description` becomes the description and
    `metadata.tags` (a comma-separated string or a list) the tags; other
    fields are ignored. The Markdown after the front matter becomes the
    instructions.

    Every other file becomes one of the skill's attachments, checked like an
    upload, and each Markdown link to one (`references/spec.pdf`,
    `./references/spec.pdf`) is rewritten to `attachment:<id>`. The skill's
    first version is an unpublished draft: read it with
    `GET /nodes/{node_id}/skill` and publish it once reviewed. `parent_id`
    must reference a live folder (root when omitted).

    400 for a file that is not a readable package, a package holding a file
    that cannot be attached (the message names them), more files than the
    import limit (100 by default), a file compressed other than stored or
    deflate, an `attachment:<id>` link to a file the package does not hold, a
    name another skill already has, or an invalid name, tags, instructions,
    description or parent. 413 for a package over the import size limit
    unpacked (50 MB by default) or a file in it over the upload limit (10 MB
    by default, images 5 MB).

    Args:
        body (BodyKnowledgeBaseImportSkill):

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
