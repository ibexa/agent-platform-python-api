from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.create_execution_response_schema import CreateExecutionResponseSchema
from ...types import Response


def _get_kwargs(
    execution_id: int,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/executions/{execution_id}/retry".format(
            execution_id=quote(str(execution_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | CreateExecutionResponseSchema | None:
    if response.status_code == 201:
        response_201 = CreateExecutionResponseSchema.from_dict(response.json())

        return response_201

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 401:
        response_401 = cast(Any, None)
        return response_401

    if response.status_code == 402:
        response_402 = cast(Any, None)
        return response_402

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
) -> Response[Any | CreateExecutionResponseSchema]:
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
) -> Response[Any | CreateExecutionResponseSchema]:
    """Retry Execution

     Retry a failed or cancelled execution.

    Runs the agent again with the same args as a new execution and returns the
    new execution ID; the original execution is left as it is. Only executions
    that ended in FAILURE or CANCELED can be retried.

    The retry answers in the same `response_format` as the execution it retries,
    even if the trigger has been reconfigured since — retrying asks for the run
    that was meant to happen, not a differently shaped one.

    Args:
        execution_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | CreateExecutionResponseSchema]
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
) -> Any | CreateExecutionResponseSchema | None:
    """Retry Execution

     Retry a failed or cancelled execution.

    Runs the agent again with the same args as a new execution and returns the
    new execution ID; the original execution is left as it is. Only executions
    that ended in FAILURE or CANCELED can be retried.

    The retry answers in the same `response_format` as the execution it retries,
    even if the trigger has been reconfigured since — retrying asks for the run
    that was meant to happen, not a differently shaped one.

    Args:
        execution_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | CreateExecutionResponseSchema
    """

    return sync_detailed(
        execution_id=execution_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    execution_id: int,
    *,
    client: AuthenticatedClient,
) -> Response[Any | CreateExecutionResponseSchema]:
    """Retry Execution

     Retry a failed or cancelled execution.

    Runs the agent again with the same args as a new execution and returns the
    new execution ID; the original execution is left as it is. Only executions
    that ended in FAILURE or CANCELED can be retried.

    The retry answers in the same `response_format` as the execution it retries,
    even if the trigger has been reconfigured since — retrying asks for the run
    that was meant to happen, not a differently shaped one.

    Args:
        execution_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | CreateExecutionResponseSchema]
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
) -> Any | CreateExecutionResponseSchema | None:
    """Retry Execution

     Retry a failed or cancelled execution.

    Runs the agent again with the same args as a new execution and returns the
    new execution ID; the original execution is left as it is. Only executions
    that ended in FAILURE or CANCELED can be retried.

    The retry answers in the same `response_format` as the execution it retries,
    even if the trigger has been reconfigured since — retrying asks for the run
    that was meant to happen, not a differently shaped one.

    Args:
        execution_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | CreateExecutionResponseSchema
    """

    return (
        await asyncio_detailed(
            execution_id=execution_id,
            client=client,
        )
    ).parsed
