from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.sub_agent_link_response_schema import SubAgentLinkResponseSchema
from ...types import Response


def _get_kwargs(
    agent_id: int,
    sub_agent_id: int,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/api/v1/agents/{agent_id}/sub-agents/{sub_agent_id}".format(
            agent_id=quote(str(agent_id), safe=""),
            sub_agent_id=quote(str(sub_agent_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | SubAgentLinkResponseSchema | None:
    if response.status_code == 200:
        response_200 = SubAgentLinkResponseSchema.from_dict(response.json())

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
) -> Response[Any | SubAgentLinkResponseSchema]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    agent_id: int,
    sub_agent_id: int,
    *,
    client: AuthenticatedClient,
) -> Response[Any | SubAgentLinkResponseSchema]:
    """Link sub-agent to agent

     Link a sub-agent to a parent agent.

    The sub-agent must have can_be_subagent=True and both agents
    must be in the same organisation.

    Users can only link sub-agents to agents they created.

    Args:
        agent_id (int):
        sub_agent_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | SubAgentLinkResponseSchema]
    """

    kwargs = _get_kwargs(
        agent_id=agent_id,
        sub_agent_id=sub_agent_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    agent_id: int,
    sub_agent_id: int,
    *,
    client: AuthenticatedClient,
) -> Any | SubAgentLinkResponseSchema | None:
    """Link sub-agent to agent

     Link a sub-agent to a parent agent.

    The sub-agent must have can_be_subagent=True and both agents
    must be in the same organisation.

    Users can only link sub-agents to agents they created.

    Args:
        agent_id (int):
        sub_agent_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | SubAgentLinkResponseSchema
    """

    return sync_detailed(
        agent_id=agent_id,
        sub_agent_id=sub_agent_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    agent_id: int,
    sub_agent_id: int,
    *,
    client: AuthenticatedClient,
) -> Response[Any | SubAgentLinkResponseSchema]:
    """Link sub-agent to agent

     Link a sub-agent to a parent agent.

    The sub-agent must have can_be_subagent=True and both agents
    must be in the same organisation.

    Users can only link sub-agents to agents they created.

    Args:
        agent_id (int):
        sub_agent_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | SubAgentLinkResponseSchema]
    """

    kwargs = _get_kwargs(
        agent_id=agent_id,
        sub_agent_id=sub_agent_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    agent_id: int,
    sub_agent_id: int,
    *,
    client: AuthenticatedClient,
) -> Any | SubAgentLinkResponseSchema | None:
    """Link sub-agent to agent

     Link a sub-agent to a parent agent.

    The sub-agent must have can_be_subagent=True and both agents
    must be in the same organisation.

    Users can only link sub-agents to agents they created.

    Args:
        agent_id (int):
        sub_agent_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | SubAgentLinkResponseSchema
    """

    return (
        await asyncio_detailed(
            agent_id=agent_id,
            sub_agent_id=sub_agent_id,
            client=client,
        )
    ).parsed
