from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...types import Response


def _get_kwargs(
    agent_id: int,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/agents/{agent_id}/export".format(
            agent_id=quote(str(agent_id), safe=""),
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
    agent_id: int,
    *,
    client: AuthenticatedClient,
) -> Response[Any]:
    """Export agent

     Export an atomic agent without modifying it.

    Requires Organisation Owner or Organisation Administrator in the caller's
    active organisation. Platform administrator status alone does not grant
    access.

    Returns the same provisioning YAML as the platform-admin export: an
    `agents` list with bundled provider and MCP server definitions. Provider,
    MCP server and sub-agent links use provisioning identifiers; sub-agents
    themselves are not bundled. Structured credentials and webhook triggers
    are excluded, as are MCP transport headers, environment and parameters.

    Returns 400 for composite agents, 403 for insufficient roles, and 404 for
    an unknown or cross-organisation agent.

    Args:
        agent_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
    """

    kwargs = _get_kwargs(
        agent_id=agent_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


async def asyncio_detailed(
    agent_id: int,
    *,
    client: AuthenticatedClient,
) -> Response[Any]:
    """Export agent

     Export an atomic agent without modifying it.

    Requires Organisation Owner or Organisation Administrator in the caller's
    active organisation. Platform administrator status alone does not grant
    access.

    Returns the same provisioning YAML as the platform-admin export: an
    `agents` list with bundled provider and MCP server definitions. Provider,
    MCP server and sub-agent links use provisioning identifiers; sub-agents
    themselves are not bundled. Structured credentials and webhook triggers
    are excluded, as are MCP transport headers, environment and parameters.

    Returns 400 for composite agents, 403 for insufficient roles, and 404 for
    an unknown or cross-organisation agent.

    Args:
        agent_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
    """

    kwargs = _get_kwargs(
        agent_id=agent_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)
