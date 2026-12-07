from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.execution_response_schema import ExecutionResponseSchema
from ...types import Response


def _get_kwargs(
    execution_id: int,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/executions/{execution_id}/cancel".format(
            execution_id=quote(str(execution_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | ExecutionResponseSchema | None:
    if response.status_code == 200:
        response_200 = ExecutionResponseSchema.from_dict(response.json())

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
) -> Response[Any | ExecutionResponseSchema]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    execution_id: int,
    *,
    client: AuthenticatedClient,
) -> Response[Any | ExecutionResponseSchema]:
    """Cancel Execution

     Cancel a running or queued agent execution.

    Revokes the background task and stops the execution as `CANCELED`. A run that
    has not started yet never runs and costs nothing.

    A run already under way is asked to stop rather than killed, and stops at the
    next step of the agent — so the response returns immediately while the worker
    is still winding the run down. The outcome is discarded and the execution stays
    `CANCELED`. Everything it consumed up to that point is charged: its tokens and
    tool calls, its wall-clock, and the per-run fee.

    Only org admins/owners or the execution creator may cancel, and only within
    their own organisation. An execution that already reached `SUCCESS`,
    `FAILURE` or `CANCELED` is refused with 400.

    Args:
        execution_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ExecutionResponseSchema]
    """

    kwargs = _get_kwargs(
        execution_id=execution_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    execution_id: int,
    *,
    client: AuthenticatedClient,
) -> Any | ExecutionResponseSchema | None:
    """Cancel Execution

     Cancel a running or queued agent execution.

    Revokes the background task and stops the execution as `CANCELED`. A run that
    has not started yet never runs and costs nothing.

    A run already under way is asked to stop rather than killed, and stops at the
    next step of the agent — so the response returns immediately while the worker
    is still winding the run down. The outcome is discarded and the execution stays
    `CANCELED`. Everything it consumed up to that point is charged: its tokens and
    tool calls, its wall-clock, and the per-run fee.

    Only org admins/owners or the execution creator may cancel, and only within
    their own organisation. An execution that already reached `SUCCESS`,
    `FAILURE` or `CANCELED` is refused with 400.

    Args:
        execution_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ExecutionResponseSchema
    """

    return sync_detailed(
        execution_id=execution_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    execution_id: int,
    *,
    client: AuthenticatedClient,
) -> Response[Any | ExecutionResponseSchema]:
    """Cancel Execution

     Cancel a running or queued agent execution.

    Revokes the background task and stops the execution as `CANCELED`. A run that
    has not started yet never runs and costs nothing.

    A run already under way is asked to stop rather than killed, and stops at the
    next step of the agent — so the response returns immediately while the worker
    is still winding the run down. The outcome is discarded and the execution stays
    `CANCELED`. Everything it consumed up to that point is charged: its tokens and
    tool calls, its wall-clock, and the per-run fee.

    Only org admins/owners or the execution creator may cancel, and only within
    their own organisation. An execution that already reached `SUCCESS`,
    `FAILURE` or `CANCELED` is refused with 400.

    Args:
        execution_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ExecutionResponseSchema]
    """

    kwargs = _get_kwargs(
        execution_id=execution_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    execution_id: int,
    *,
    client: AuthenticatedClient,
) -> Any | ExecutionResponseSchema | None:
    """Cancel Execution

     Cancel a running or queued agent execution.

    Revokes the background task and stops the execution as `CANCELED`. A run that
    has not started yet never runs and costs nothing.

    A run already under way is asked to stop rather than killed, and stops at the
    next step of the agent — so the response returns immediately while the worker
    is still winding the run down. The outcome is discarded and the execution stays
    `CANCELED`. Everything it consumed up to that point is charged: its tokens and
    tool calls, its wall-clock, and the per-run fee.

    Only org admins/owners or the execution creator may cancel, and only within
    their own organisation. An execution that already reached `SUCCESS`,
    `FAILURE` or `CANCELED` is refused with 400.

    Args:
        execution_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ExecutionResponseSchema
    """

    return (
        await asyncio_detailed(
            execution_id=execution_id,
            client=client,
        )
    ).parsed
