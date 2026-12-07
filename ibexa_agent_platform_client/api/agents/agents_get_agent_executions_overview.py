from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.agent_executions_overview_response_schema import (
    AgentExecutionsOverviewResponseSchema,
)
from ...types import Response


def _get_kwargs(
    agent_id: int,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/agents/{agent_id}/executions/overview".format(
            agent_id=quote(str(agent_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> AgentExecutionsOverviewResponseSchema | Any | None:
    if response.status_code == 200:
        response_200 = AgentExecutionsOverviewResponseSchema.from_dict(response.json())

        return response_200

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
) -> Response[AgentExecutionsOverviewResponseSchema | Any]:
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
) -> Response[AgentExecutionsOverviewResponseSchema | Any]:
    """Get Agent Executions Overview

     Get the "Executions" tab summary for an agent.

    Returns the count and list of currently running executions (PENDING or
    STARTED), the next scheduled execution time (the earliest across the
    agent's active schedule-type triggers, if any), the most recent
    successful execution, the most recent failed execution, and the top 3
    triggers by all-time execution count. Each item carries its trigger info
    (label, description, icon, config) where a trigger is known — executions
    predating trigger attribution, or whose trigger was since deleted, carry
    a null trigger. Accessible by any member of the agent's organisation.

    Args:
        agent_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgentExecutionsOverviewResponseSchema | Any]
    """

    kwargs = _get_kwargs(
        agent_id=agent_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    agent_id: int,
    *,
    client: AuthenticatedClient,
) -> AgentExecutionsOverviewResponseSchema | Any | None:
    """Get Agent Executions Overview

     Get the "Executions" tab summary for an agent.

    Returns the count and list of currently running executions (PENDING or
    STARTED), the next scheduled execution time (the earliest across the
    agent's active schedule-type triggers, if any), the most recent
    successful execution, the most recent failed execution, and the top 3
    triggers by all-time execution count. Each item carries its trigger info
    (label, description, icon, config) where a trigger is known — executions
    predating trigger attribution, or whose trigger was since deleted, carry
    a null trigger. Accessible by any member of the agent's organisation.

    Args:
        agent_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgentExecutionsOverviewResponseSchema | Any
    """

    return sync_detailed(
        agent_id=agent_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    agent_id: int,
    *,
    client: AuthenticatedClient,
) -> Response[AgentExecutionsOverviewResponseSchema | Any]:
    """Get Agent Executions Overview

     Get the "Executions" tab summary for an agent.

    Returns the count and list of currently running executions (PENDING or
    STARTED), the next scheduled execution time (the earliest across the
    agent's active schedule-type triggers, if any), the most recent
    successful execution, the most recent failed execution, and the top 3
    triggers by all-time execution count. Each item carries its trigger info
    (label, description, icon, config) where a trigger is known — executions
    predating trigger attribution, or whose trigger was since deleted, carry
    a null trigger. Accessible by any member of the agent's organisation.

    Args:
        agent_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgentExecutionsOverviewResponseSchema | Any]
    """

    kwargs = _get_kwargs(
        agent_id=agent_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    agent_id: int,
    *,
    client: AuthenticatedClient,
) -> AgentExecutionsOverviewResponseSchema | Any | None:
    """Get Agent Executions Overview

     Get the "Executions" tab summary for an agent.

    Returns the count and list of currently running executions (PENDING or
    STARTED), the next scheduled execution time (the earliest across the
    agent's active schedule-type triggers, if any), the most recent
    successful execution, the most recent failed execution, and the top 3
    triggers by all-time execution count. Each item carries its trigger info
    (label, description, icon, config) where a trigger is known — executions
    predating trigger attribution, or whose trigger was since deleted, carry
    a null trigger. Accessible by any member of the agent's organisation.

    Args:
        agent_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgentExecutionsOverviewResponseSchema | Any
    """

    return (
        await asyncio_detailed(
            agent_id=agent_id,
            client=client,
        )
    ).parsed
