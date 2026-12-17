from http import HTTPStatus
from typing import Any, cast

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.knowledge_skill_list_response_schema import (
    KnowledgeSkillListResponseSchema,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    tag: list[str] | None | Unset = UNSET,
    search: None | str | Unset = UNSET,
    published: bool | None | Unset = UNSET,
    skip: int | Unset = 0,
    limit: int | Unset = 25,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_tag: list[str] | None | Unset
    if isinstance(tag, Unset):
        json_tag = UNSET
    elif isinstance(tag, list):
        json_tag = tag

    else:
        json_tag = tag
    params["tag"] = json_tag

    json_search: None | str | Unset
    if isinstance(search, Unset):
        json_search = UNSET
    else:
        json_search = search
    params["search"] = json_search

    json_published: bool | None | Unset
    if isinstance(published, Unset):
        json_published = UNSET
    else:
        json_published = published
    params["published"] = json_published

    params["skip"] = skip

    params["limit"] = limit

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/knowledge-base/skills",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | KnowledgeSkillListResponseSchema | None:
    if response.status_code == 200:
        response_200 = KnowledgeSkillListResponseSchema.from_dict(response.json())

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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Any | KnowledgeSkillListResponseSchema]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    tag: list[str] | None | Unset = UNSET,
    search: None | str | Unset = UNSET,
    published: bool | None | Unset = UNSET,
    skip: int | Unset = 0,
    limit: int | Unset = 25,
) -> Response[Any | KnowledgeSkillListResponseSchema]:
    """List skills

     List the organisation's skills, wherever they sit in the tree.

    Each skill is described by its published version, or by its latest version
    when it has never been published; `draft_version_id` names unpublished
    changes waiting. Filters combine with AND: repeat `tag` to require several
    tags, `search` matches the name and description, and `published` narrows to
    skills that have (or have never had) a published version. Ordered by name.

    Args:
        tag (list[str] | None | Unset): Only skills carrying this tag; repeat the parameter to
            require several (all must match). Compared trimmed and lowercased; a value that is not a
            valid tag is rejected (400).
        search (None | str | Unset): Search skills by name or description (case-insensitive
            substring match). Must be 3–128 characters.
        published (bool | None | Unset): true: only skills with a published version, the ones that
            can be attached to an agent. false: only skills never published. Omitted: both.
        skip (int | Unset): Number of items to skip Default: 0.
        limit (int | Unset): Maximum number of items to return Default: 25.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | KnowledgeSkillListResponseSchema]
    """

    kwargs = _get_kwargs(
        tag=tag,
        search=search,
        published=published,
        skip=skip,
        limit=limit,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    tag: list[str] | None | Unset = UNSET,
    search: None | str | Unset = UNSET,
    published: bool | None | Unset = UNSET,
    skip: int | Unset = 0,
    limit: int | Unset = 25,
) -> Any | KnowledgeSkillListResponseSchema | None:
    """List skills

     List the organisation's skills, wherever they sit in the tree.

    Each skill is described by its published version, or by its latest version
    when it has never been published; `draft_version_id` names unpublished
    changes waiting. Filters combine with AND: repeat `tag` to require several
    tags, `search` matches the name and description, and `published` narrows to
    skills that have (or have never had) a published version. Ordered by name.

    Args:
        tag (list[str] | None | Unset): Only skills carrying this tag; repeat the parameter to
            require several (all must match). Compared trimmed and lowercased; a value that is not a
            valid tag is rejected (400).
        search (None | str | Unset): Search skills by name or description (case-insensitive
            substring match). Must be 3–128 characters.
        published (bool | None | Unset): true: only skills with a published version, the ones that
            can be attached to an agent. false: only skills never published. Omitted: both.
        skip (int | Unset): Number of items to skip Default: 0.
        limit (int | Unset): Maximum number of items to return Default: 25.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | KnowledgeSkillListResponseSchema
    """

    return sync_detailed(
        client=client,
        tag=tag,
        search=search,
        published=published,
        skip=skip,
        limit=limit,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    tag: list[str] | None | Unset = UNSET,
    search: None | str | Unset = UNSET,
    published: bool | None | Unset = UNSET,
    skip: int | Unset = 0,
    limit: int | Unset = 25,
) -> Response[Any | KnowledgeSkillListResponseSchema]:
    """List skills

     List the organisation's skills, wherever they sit in the tree.

    Each skill is described by its published version, or by its latest version
    when it has never been published; `draft_version_id` names unpublished
    changes waiting. Filters combine with AND: repeat `tag` to require several
    tags, `search` matches the name and description, and `published` narrows to
    skills that have (or have never had) a published version. Ordered by name.

    Args:
        tag (list[str] | None | Unset): Only skills carrying this tag; repeat the parameter to
            require several (all must match). Compared trimmed and lowercased; a value that is not a
            valid tag is rejected (400).
        search (None | str | Unset): Search skills by name or description (case-insensitive
            substring match). Must be 3–128 characters.
        published (bool | None | Unset): true: only skills with a published version, the ones that
            can be attached to an agent. false: only skills never published. Omitted: both.
        skip (int | Unset): Number of items to skip Default: 0.
        limit (int | Unset): Maximum number of items to return Default: 25.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | KnowledgeSkillListResponseSchema]
    """

    kwargs = _get_kwargs(
        tag=tag,
        search=search,
        published=published,
        skip=skip,
        limit=limit,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    tag: list[str] | None | Unset = UNSET,
    search: None | str | Unset = UNSET,
    published: bool | None | Unset = UNSET,
    skip: int | Unset = 0,
    limit: int | Unset = 25,
) -> Any | KnowledgeSkillListResponseSchema | None:
    """List skills

     List the organisation's skills, wherever they sit in the tree.

    Each skill is described by its published version, or by its latest version
    when it has never been published; `draft_version_id` names unpublished
    changes waiting. Filters combine with AND: repeat `tag` to require several
    tags, `search` matches the name and description, and `published` narrows to
    skills that have (or have never had) a published version. Ordered by name.

    Args:
        tag (list[str] | None | Unset): Only skills carrying this tag; repeat the parameter to
            require several (all must match). Compared trimmed and lowercased; a value that is not a
            valid tag is rejected (400).
        search (None | str | Unset): Search skills by name or description (case-insensitive
            substring match). Must be 3–128 characters.
        published (bool | None | Unset): true: only skills with a published version, the ones that
            can be attached to an agent. false: only skills never published. Omitted: both.
        skip (int | Unset): Number of items to skip Default: 0.
        limit (int | Unset): Maximum number of items to return Default: 25.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | KnowledgeSkillListResponseSchema
    """

    return (
        await asyncio_detailed(
            client=client,
            tag=tag,
            search=search,
            published=published,
            skip=skip,
            limit=limit,
        )
    ).parsed
