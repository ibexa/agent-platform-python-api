from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...types import Response


def _get_kwargs(
    node_id: int,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/knowledge-base/nodes/{node_id}/skill/export".format(
            node_id=quote(str(node_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | None:
    if response.status_code == 400:
        return None

    if response.status_code == 401:
        return None

    if response.status_code == 403:
        return None

    if response.status_code == 404:
        return None

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Any]:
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
) -> Response[Any]:
    """Export skill

     Download a skill as a `.skill` file, to install it in an Agent Skills tool.

    Packs the version `GET /nodes/{node_id}/skill` shows: the published one, or
    the latest if the skill has never been published. The file is a zip of one
    folder named after the skill, holding `SKILL.md` (front matter with `name`,
    `description` and `metadata` with the tags and version number, then the
    instructions), with the images the instructions link under `assets/` and
    the other linked files under `references/`. Each `attachment:<id>` link is
    rewritten to the file's path in the folder; attachments the instructions
    do not link are left out. Read-only. 400 if the node is not a skill or the
    linked attachments are over the export size limit (50 MB by default); 404
    if it does not exist in the caller's organisation.

    Args:
        node_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
    """

    kwargs = _get_kwargs(
        node_id=node_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


async def asyncio_detailed(
    node_id: int,
    *,
    client: AuthenticatedClient,
) -> Response[Any]:
    """Export skill

     Download a skill as a `.skill` file, to install it in an Agent Skills tool.

    Packs the version `GET /nodes/{node_id}/skill` shows: the published one, or
    the latest if the skill has never been published. The file is a zip of one
    folder named after the skill, holding `SKILL.md` (front matter with `name`,
    `description` and `metadata` with the tags and version number, then the
    instructions), with the images the instructions link under `assets/` and
    the other linked files under `references/`. Each `attachment:<id>` link is
    rewritten to the file's path in the folder; attachments the instructions
    do not link are left out. Read-only. 400 if the node is not a skill or the
    linked attachments are over the export size limit (50 MB by default); 404
    if it does not exist in the caller's organisation.

    Args:
        node_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
    """

    kwargs = _get_kwargs(
        node_id=node_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)
