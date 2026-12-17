from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.agent_mcp_server_link_response_schema import (
    AgentMCPServerLinkResponseSchema,
)
from ...models.link_mcp_server_payload_schema import LinkMCPServerPayloadSchema
from ...types import Response


def _get_kwargs(
    agent_id: int,
    server_id: int,
    *,
    body: LinkMCPServerPayloadSchema,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/api/v1/agents/{agent_id}/mcp-servers/{server_id}".format(
            agent_id=quote(str(agent_id), safe=""),
            server_id=quote(str(server_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> AgentMCPServerLinkResponseSchema | Any | None:
    if response.status_code == 200:
        response_200 = AgentMCPServerLinkResponseSchema.from_dict(response.json())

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
) -> Response[AgentMCPServerLinkResponseSchema | Any]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    agent_id: int,
    server_id: int,
    *,
    client: AuthenticatedClient,
    body: LinkMCPServerPayloadSchema,
) -> Response[AgentMCPServerLinkResponseSchema | Any]:
    """Link MCP server to agent

     Link an MCP server to an agent with specified enabled tools.

    Creates or updates the link between an agent and an MCP server.
    The enabled_tools list specifies which tools from the MCP server
    should be available to this agent.

    Users can only link MCP servers to agents they created, and both
    the agent and MCP server must be in the user's organisation.

    Args:
        agent_id (int):
        server_id (int):
        body (LinkMCPServerPayloadSchema): Pydantic schema for linking an MCP server to an agent.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgentMCPServerLinkResponseSchema | Any]
    """

    kwargs = _get_kwargs(
        agent_id=agent_id,
        server_id=server_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    agent_id: int,
    server_id: int,
    *,
    client: AuthenticatedClient,
    body: LinkMCPServerPayloadSchema,
) -> AgentMCPServerLinkResponseSchema | Any | None:
    """Link MCP server to agent

     Link an MCP server to an agent with specified enabled tools.

    Creates or updates the link between an agent and an MCP server.
    The enabled_tools list specifies which tools from the MCP server
    should be available to this agent.

    Users can only link MCP servers to agents they created, and both
    the agent and MCP server must be in the user's organisation.

    Args:
        agent_id (int):
        server_id (int):
        body (LinkMCPServerPayloadSchema): Pydantic schema for linking an MCP server to an agent.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgentMCPServerLinkResponseSchema | Any
    """

    return sync_detailed(
        agent_id=agent_id,
        server_id=server_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    agent_id: int,
    server_id: int,
    *,
    client: AuthenticatedClient,
    body: LinkMCPServerPayloadSchema,
) -> Response[AgentMCPServerLinkResponseSchema | Any]:
    """Link MCP server to agent

     Link an MCP server to an agent with specified enabled tools.

    Creates or updates the link between an agent and an MCP server.
    The enabled_tools list specifies which tools from the MCP server
    should be available to this agent.

    Users can only link MCP servers to agents they created, and both
    the agent and MCP server must be in the user's organisation.

    Args:
        agent_id (int):
        server_id (int):
        body (LinkMCPServerPayloadSchema): Pydantic schema for linking an MCP server to an agent.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgentMCPServerLinkResponseSchema | Any]
    """

    kwargs = _get_kwargs(
        agent_id=agent_id,
        server_id=server_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    agent_id: int,
    server_id: int,
    *,
    client: AuthenticatedClient,
    body: LinkMCPServerPayloadSchema,
) -> AgentMCPServerLinkResponseSchema | Any | None:
    """Link MCP server to agent

     Link an MCP server to an agent with specified enabled tools.

    Creates or updates the link between an agent and an MCP server.
    The enabled_tools list specifies which tools from the MCP server
    should be available to this agent.

    Users can only link MCP servers to agents they created, and both
    the agent and MCP server must be in the user's organisation.

    Args:
        agent_id (int):
        server_id (int):
        body (LinkMCPServerPayloadSchema): Pydantic schema for linking an MCP server to an agent.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgentMCPServerLinkResponseSchema | Any
    """

    return (
        await asyncio_detailed(
            agent_id=agent_id,
            server_id=server_id,
            client=client,
            body=body,
        )
    ).parsed
