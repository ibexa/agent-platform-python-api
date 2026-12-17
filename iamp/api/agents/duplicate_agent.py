from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.duplicate_agent_payload_schema import DuplicateAgentPayloadSchema
from ...models.duplicate_agent_response_schema import DuplicateAgentResponseSchema
from ...types import UNSET, Response, Unset


def _get_kwargs(
    agent_id: int,
    *,
    body: DuplicateAgentPayloadSchema | None | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/agents/{agent_id}/duplicate".format(
            agent_id=quote(str(agent_id), safe=""),
        ),
    }

    if isinstance(body, DuplicateAgentPayloadSchema):
        _kwargs["json"] = body.to_dict()
    elif not isinstance(body, Unset):
        _kwargs["json"] = body

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | DuplicateAgentResponseSchema | None:
    if response.status_code == 201:
        response_201 = DuplicateAgentResponseSchema.from_dict(response.json())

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

    if response.status_code == 502:
        response_502 = cast(Any, None)
        return response_502

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Any | DuplicateAgentResponseSchema]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    agent_id: int,
    *,
    client: AuthenticatedClient,
    body: DuplicateAgentPayloadSchema | None | Unset = UNSET,
) -> Response[Any | DuplicateAgentResponseSchema]:
    """Duplicate agent

     Create a new agent with everything an existing atomic agent is set up with.

    Any member of the agent's organisation can duplicate it, and becomes the
    new agent's creator. The new agent gets the source's settings, model,
    knowledge-base and memory access, eval config, skills, MCP server links
    with their enabled tools, sub-agents, memory policy and triggers. Bookmarks,
    memories, conversations, executions and the link to the agents catalog
    entry the source was created from are not copied.

    The body is optional. Without a `name`, the new agent is called
    '<source name> (duplicate)', or '<source name> (duplicate) (2)', '(3)', ...
    when that name is taken. A `name` that is sent is used as is, and is a 400
    when another agent already has it. The identifier is always generated from
    the name and made unique.

    Each trigger is copied as a new trigger. A webhook trigger gets a new
    token, which is never returned, so set your own token on it with the
    trigger update to get its URL. A remote trigger registers a new webhook
    with its 3rd party, and a scheduled trigger starts running on its own
    schedule. If any trigger cannot be copied (400 naming the trigger whose
    config no longer passes validation; 502 when a 3rd party cannot be
    reached; 500 when the scheduler cannot register a scheduled trigger),
    nothing is created.

    Returns 400 for a composite agent and 404 for an unknown or
    cross-organisation agent.

    Args:
        agent_id (int):
        body (DuplicateAgentPayloadSchema | None | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | DuplicateAgentResponseSchema]
    """

    kwargs = _get_kwargs(
        agent_id=agent_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    agent_id: int,
    *,
    client: AuthenticatedClient,
    body: DuplicateAgentPayloadSchema | None | Unset = UNSET,
) -> Any | DuplicateAgentResponseSchema | None:
    """Duplicate agent

     Create a new agent with everything an existing atomic agent is set up with.

    Any member of the agent's organisation can duplicate it, and becomes the
    new agent's creator. The new agent gets the source's settings, model,
    knowledge-base and memory access, eval config, skills, MCP server links
    with their enabled tools, sub-agents, memory policy and triggers. Bookmarks,
    memories, conversations, executions and the link to the agents catalog
    entry the source was created from are not copied.

    The body is optional. Without a `name`, the new agent is called
    '<source name> (duplicate)', or '<source name> (duplicate) (2)', '(3)', ...
    when that name is taken. A `name` that is sent is used as is, and is a 400
    when another agent already has it. The identifier is always generated from
    the name and made unique.

    Each trigger is copied as a new trigger. A webhook trigger gets a new
    token, which is never returned, so set your own token on it with the
    trigger update to get its URL. A remote trigger registers a new webhook
    with its 3rd party, and a scheduled trigger starts running on its own
    schedule. If any trigger cannot be copied (400 naming the trigger whose
    config no longer passes validation; 502 when a 3rd party cannot be
    reached; 500 when the scheduler cannot register a scheduled trigger),
    nothing is created.

    Returns 400 for a composite agent and 404 for an unknown or
    cross-organisation agent.

    Args:
        agent_id (int):
        body (DuplicateAgentPayloadSchema | None | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | DuplicateAgentResponseSchema
    """

    return sync_detailed(
        agent_id=agent_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    agent_id: int,
    *,
    client: AuthenticatedClient,
    body: DuplicateAgentPayloadSchema | None | Unset = UNSET,
) -> Response[Any | DuplicateAgentResponseSchema]:
    """Duplicate agent

     Create a new agent with everything an existing atomic agent is set up with.

    Any member of the agent's organisation can duplicate it, and becomes the
    new agent's creator. The new agent gets the source's settings, model,
    knowledge-base and memory access, eval config, skills, MCP server links
    with their enabled tools, sub-agents, memory policy and triggers. Bookmarks,
    memories, conversations, executions and the link to the agents catalog
    entry the source was created from are not copied.

    The body is optional. Without a `name`, the new agent is called
    '<source name> (duplicate)', or '<source name> (duplicate) (2)', '(3)', ...
    when that name is taken. A `name` that is sent is used as is, and is a 400
    when another agent already has it. The identifier is always generated from
    the name and made unique.

    Each trigger is copied as a new trigger. A webhook trigger gets a new
    token, which is never returned, so set your own token on it with the
    trigger update to get its URL. A remote trigger registers a new webhook
    with its 3rd party, and a scheduled trigger starts running on its own
    schedule. If any trigger cannot be copied (400 naming the trigger whose
    config no longer passes validation; 502 when a 3rd party cannot be
    reached; 500 when the scheduler cannot register a scheduled trigger),
    nothing is created.

    Returns 400 for a composite agent and 404 for an unknown or
    cross-organisation agent.

    Args:
        agent_id (int):
        body (DuplicateAgentPayloadSchema | None | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | DuplicateAgentResponseSchema]
    """

    kwargs = _get_kwargs(
        agent_id=agent_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    agent_id: int,
    *,
    client: AuthenticatedClient,
    body: DuplicateAgentPayloadSchema | None | Unset = UNSET,
) -> Any | DuplicateAgentResponseSchema | None:
    """Duplicate agent

     Create a new agent with everything an existing atomic agent is set up with.

    Any member of the agent's organisation can duplicate it, and becomes the
    new agent's creator. The new agent gets the source's settings, model,
    knowledge-base and memory access, eval config, skills, MCP server links
    with their enabled tools, sub-agents, memory policy and triggers. Bookmarks,
    memories, conversations, executions and the link to the agents catalog
    entry the source was created from are not copied.

    The body is optional. Without a `name`, the new agent is called
    '<source name> (duplicate)', or '<source name> (duplicate) (2)', '(3)', ...
    when that name is taken. A `name` that is sent is used as is, and is a 400
    when another agent already has it. The identifier is always generated from
    the name and made unique.

    Each trigger is copied as a new trigger. A webhook trigger gets a new
    token, which is never returned, so set your own token on it with the
    trigger update to get its URL. A remote trigger registers a new webhook
    with its 3rd party, and a scheduled trigger starts running on its own
    schedule. If any trigger cannot be copied (400 naming the trigger whose
    config no longer passes validation; 502 when a 3rd party cannot be
    reached; 500 when the scheduler cannot register a scheduled trigger),
    nothing is created.

    Returns 400 for a composite agent and 404 for an unknown or
    cross-organisation agent.

    Args:
        agent_id (int):
        body (DuplicateAgentPayloadSchema | None | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | DuplicateAgentResponseSchema
    """

    return (
        await asyncio_detailed(
            agent_id=agent_id,
            client=client,
            body=body,
        )
    ).parsed
