from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.agents_using_knowledge_node_list_response_schema import (
    AgentsUsingKnowledgeNodeListResponseSchema,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    node_id: int,
    *,
    skip: int | Unset = 0,
    limit: int | Unset = 100,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["skip"] = skip

    params["limit"] = limit

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/knowledge-base/nodes/{node_id}/agents".format(
            node_id=quote(str(node_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> AgentsUsingKnowledgeNodeListResponseSchema | Any | None:
    if response.status_code == 200:
        response_200 = AgentsUsingKnowledgeNodeListResponseSchema.from_dict(
            response.json()
        )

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
) -> Response[AgentsUsingKnowledgeNodeListResponseSchema | Any]:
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
    skip: int | Unset = 0,
    limit: int | Unset = 100,
) -> Response[AgentsUsingKnowledgeNodeListResponseSchema | Any]:
    """List agents using knowledge node

     List agents that use the given knowledge-base node.

    An agent uses a node when its knowledge-base branch covers it (the node or
    one of its ancestor folders), or, for a skill, when the skill is attached to
    it. Returns a paginated list of agents sorted alphabetically (A-Z). Each item
    includes the agent's id, identifier, name, description, enabled status and
    whether the node is attached to it as a skill.

    404 if the node does not exist in the caller's organisation.

    Args:
        node_id (int):
        skip (int | Unset):  Default: 0.
        limit (int | Unset):  Default: 100.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgentsUsingKnowledgeNodeListResponseSchema | Any]
    """

    kwargs = _get_kwargs(
        node_id=node_id,
        skip=skip,
        limit=limit,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    node_id: int,
    *,
    client: AuthenticatedClient,
    skip: int | Unset = 0,
    limit: int | Unset = 100,
) -> AgentsUsingKnowledgeNodeListResponseSchema | Any | None:
    """List agents using knowledge node

     List agents that use the given knowledge-base node.

    An agent uses a node when its knowledge-base branch covers it (the node or
    one of its ancestor folders), or, for a skill, when the skill is attached to
    it. Returns a paginated list of agents sorted alphabetically (A-Z). Each item
    includes the agent's id, identifier, name, description, enabled status and
    whether the node is attached to it as a skill.

    404 if the node does not exist in the caller's organisation.

    Args:
        node_id (int):
        skip (int | Unset):  Default: 0.
        limit (int | Unset):  Default: 100.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgentsUsingKnowledgeNodeListResponseSchema | Any
    """

    return sync_detailed(
        node_id=node_id,
        client=client,
        skip=skip,
        limit=limit,
    ).parsed


async def asyncio_detailed(
    node_id: int,
    *,
    client: AuthenticatedClient,
    skip: int | Unset = 0,
    limit: int | Unset = 100,
) -> Response[AgentsUsingKnowledgeNodeListResponseSchema | Any]:
    """List agents using knowledge node

     List agents that use the given knowledge-base node.

    An agent uses a node when its knowledge-base branch covers it (the node or
    one of its ancestor folders), or, for a skill, when the skill is attached to
    it. Returns a paginated list of agents sorted alphabetically (A-Z). Each item
    includes the agent's id, identifier, name, description, enabled status and
    whether the node is attached to it as a skill.

    404 if the node does not exist in the caller's organisation.

    Args:
        node_id (int):
        skip (int | Unset):  Default: 0.
        limit (int | Unset):  Default: 100.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgentsUsingKnowledgeNodeListResponseSchema | Any]
    """

    kwargs = _get_kwargs(
        node_id=node_id,
        skip=skip,
        limit=limit,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    node_id: int,
    *,
    client: AuthenticatedClient,
    skip: int | Unset = 0,
    limit: int | Unset = 100,
) -> AgentsUsingKnowledgeNodeListResponseSchema | Any | None:
    """List agents using knowledge node

     List agents that use the given knowledge-base node.

    An agent uses a node when its knowledge-base branch covers it (the node or
    one of its ancestor folders), or, for a skill, when the skill is attached to
    it. Returns a paginated list of agents sorted alphabetically (A-Z). Each item
    includes the agent's id, identifier, name, description, enabled status and
    whether the node is attached to it as a skill.

    404 if the node does not exist in the caller's organisation.

    Args:
        node_id (int):
        skip (int | Unset):  Default: 0.
        limit (int | Unset):  Default: 100.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgentsUsingKnowledgeNodeListResponseSchema | Any
    """

    return (
        await asyncio_detailed(
            node_id=node_id,
            client=client,
            skip=skip,
            limit=limit,
        )
    ).parsed
