from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.execution_step_list_response_schema import (
    ExecutionStepListResponseSchema,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    execution_id: int,
    *,
    cursor: int | None | Unset = UNSET,
    limit: int | Unset = 25,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_cursor: int | None | Unset
    if isinstance(cursor, Unset):
        json_cursor = UNSET
    else:
        json_cursor = cursor
    params["cursor"] = json_cursor

    params["limit"] = limit

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/executions/{execution_id}/steps".format(
            execution_id=quote(str(execution_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | ExecutionStepListResponseSchema | None:
    if response.status_code == 200:
        response_200 = ExecutionStepListResponseSchema.from_dict(response.json())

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
) -> Response[Any | ExecutionStepListResponseSchema]:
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
    cursor: int | None | Unset = UNSET,
    limit: int | Unset = 25,
) -> Response[Any | ExecutionStepListResponseSchema]:
    """List execution steps

     List what the agent did during a run, in the order it happened.

    Each step is one tool call and how it turned out, followed by the reply the
    agent finished on.

    `title` and `status` are recorded as the run happens and are available as
    soon as it ends. `description` is written afterwards by a background job, so
    it is null on a run that has just finished and stays null if that job could
    not complete.

    Returns an empty list for a run that never got as far as holding a
    conversation. A run that failed lists the steps that finished before the
    failure, and reports the failure itself through its own status.

    Users can only access executions within their organisation.

    Args:
        execution_id (int):
        cursor (int | None | Unset): Resume after this step's `order`. Omit to start from the
            beginning of the run
        limit (int | Unset): Maximum number of steps to return Default: 25.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ExecutionStepListResponseSchema]
    """

    kwargs = _get_kwargs(
        execution_id=execution_id,
        cursor=cursor,
        limit=limit,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    execution_id: int,
    *,
    client: AuthenticatedClient,
    cursor: int | None | Unset = UNSET,
    limit: int | Unset = 25,
) -> Any | ExecutionStepListResponseSchema | None:
    """List execution steps

     List what the agent did during a run, in the order it happened.

    Each step is one tool call and how it turned out, followed by the reply the
    agent finished on.

    `title` and `status` are recorded as the run happens and are available as
    soon as it ends. `description` is written afterwards by a background job, so
    it is null on a run that has just finished and stays null if that job could
    not complete.

    Returns an empty list for a run that never got as far as holding a
    conversation. A run that failed lists the steps that finished before the
    failure, and reports the failure itself through its own status.

    Users can only access executions within their organisation.

    Args:
        execution_id (int):
        cursor (int | None | Unset): Resume after this step's `order`. Omit to start from the
            beginning of the run
        limit (int | Unset): Maximum number of steps to return Default: 25.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ExecutionStepListResponseSchema
    """

    return sync_detailed(
        execution_id=execution_id,
        client=client,
        cursor=cursor,
        limit=limit,
    ).parsed


async def asyncio_detailed(
    execution_id: int,
    *,
    client: AuthenticatedClient,
    cursor: int | None | Unset = UNSET,
    limit: int | Unset = 25,
) -> Response[Any | ExecutionStepListResponseSchema]:
    """List execution steps

     List what the agent did during a run, in the order it happened.

    Each step is one tool call and how it turned out, followed by the reply the
    agent finished on.

    `title` and `status` are recorded as the run happens and are available as
    soon as it ends. `description` is written afterwards by a background job, so
    it is null on a run that has just finished and stays null if that job could
    not complete.

    Returns an empty list for a run that never got as far as holding a
    conversation. A run that failed lists the steps that finished before the
    failure, and reports the failure itself through its own status.

    Users can only access executions within their organisation.

    Args:
        execution_id (int):
        cursor (int | None | Unset): Resume after this step's `order`. Omit to start from the
            beginning of the run
        limit (int | Unset): Maximum number of steps to return Default: 25.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ExecutionStepListResponseSchema]
    """

    kwargs = _get_kwargs(
        execution_id=execution_id,
        cursor=cursor,
        limit=limit,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    execution_id: int,
    *,
    client: AuthenticatedClient,
    cursor: int | None | Unset = UNSET,
    limit: int | Unset = 25,
) -> Any | ExecutionStepListResponseSchema | None:
    """List execution steps

     List what the agent did during a run, in the order it happened.

    Each step is one tool call and how it turned out, followed by the reply the
    agent finished on.

    `title` and `status` are recorded as the run happens and are available as
    soon as it ends. `description` is written afterwards by a background job, so
    it is null on a run that has just finished and stays null if that job could
    not complete.

    Returns an empty list for a run that never got as far as holding a
    conversation. A run that failed lists the steps that finished before the
    failure, and reports the failure itself through its own status.

    Users can only access executions within their organisation.

    Args:
        execution_id (int):
        cursor (int | None | Unset): Resume after this step's `order`. Omit to start from the
            beginning of the run
        limit (int | Unset): Maximum number of steps to return Default: 25.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ExecutionStepListResponseSchema
    """

    return (
        await asyncio_detailed(
            execution_id=execution_id,
            client=client,
            cursor=cursor,
            limit=limit,
        )
    ).parsed
