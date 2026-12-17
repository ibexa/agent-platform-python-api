from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.execution_trace_response_schema import ExecutionTraceResponseSchema
from ...models.trace_step_type import TraceStepType
from ...types import UNSET, Response, Unset


def _get_kwargs(
    execution_id: int,
    *,
    cursor: int | None | Unset = UNSET,
    limit: int | Unset = 25,
    attempt: int | None | Unset = UNSET,
    parent_step_id: int | None | Unset = UNSET,
    type_: list[TraceStepType] | None | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_cursor: int | None | Unset
    if isinstance(cursor, Unset):
        json_cursor = UNSET
    else:
        json_cursor = cursor
    params["cursor"] = json_cursor

    params["limit"] = limit

    json_attempt: int | None | Unset
    if isinstance(attempt, Unset):
        json_attempt = UNSET
    else:
        json_attempt = attempt
    params["attempt"] = json_attempt

    json_parent_step_id: int | None | Unset
    if isinstance(parent_step_id, Unset):
        json_parent_step_id = UNSET
    else:
        json_parent_step_id = parent_step_id
    params["parent_step_id"] = json_parent_step_id

    json_type_: list[str] | None | Unset
    if isinstance(type_, Unset):
        json_type_ = UNSET
    elif isinstance(type_, list):
        json_type_ = []
        for type_type_0_item_data in type_:
            type_type_0_item = type_type_0_item_data.value
            json_type_.append(type_type_0_item)

    else:
        json_type_ = type_
    params["type"] = json_type_

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/executions/{execution_id}/trace".format(
            execution_id=quote(str(execution_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | ExecutionTraceResponseSchema | None:
    if response.status_code == 200:
        response_200 = ExecutionTraceResponseSchema.from_dict(response.json())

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
) -> Response[Any | ExecutionTraceResponseSchema]:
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
    attempt: int | None | Unset = UNSET,
    parent_step_id: int | None | Unset = UNSET,
    type_: list[TraceStepType] | None | Unset = UNSET,
) -> Response[Any | ExecutionTraceResponseSchema]:
    """Get execution trace

     List every model call, tool attempt and summary of a run, in the order they
    started.

    Each attempt starts with an `input` step: the run's arguments, the user who
    started it and the trigger that did. Steps are written as the run happens,
    so a running, failed or canceled run shows every step it took. A step still in progress has status
    `running`; one
    the run never finished has `interrupted`. A retried tool shows one step per
    attempt.

    Lists the latest attempt of the run unless `attempt` names another, and its
    top-level steps unless `parent_step_id` names the delegation step whose
    nested steps to list. With `parent_step_id` and no `attempt`, the attempt
    is that step's own, so a step with `has_children` can be followed as it is.
    `type` narrows the page to those step types. Filters compose as AND.

    `recorded` is false when the run has no recorded attempt: for a run from
    before the trace was recorded, whose steps are rebuilt from its
    conversation, and for one that never started.

    Users can only access executions within their organisation. An unknown
    execution, one of another organisation, and a `parent_step_id` that is not
    one of this run's steps all return 404.

    Args:
        execution_id (int):
        cursor (int | None | Unset): Pass the previous page's `next_cursor` to read the next page.
            Omit to start from the run's first step
        limit (int | Unset): Maximum number of steps to return Default: 25.
        attempt (int | None | Unset): Which attempt of the run to list, from 1. Omit for the
            latest, or with `parent_step_id`, for that step's attempt. Ignored for a run from before
            the trace, which has one
        parent_step_id (int | None | Unset): List the steps nested under this step, such as a
            delegation's sub-agent steps. Omit for the run's top-level steps
        type_ (list[TraceStepType] | None | Unset): Only list steps of these types. Repeat to list
            several

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ExecutionTraceResponseSchema]
    """

    kwargs = _get_kwargs(
        execution_id=execution_id,
        cursor=cursor,
        limit=limit,
        attempt=attempt,
        parent_step_id=parent_step_id,
        type_=type_,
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
    attempt: int | None | Unset = UNSET,
    parent_step_id: int | None | Unset = UNSET,
    type_: list[TraceStepType] | None | Unset = UNSET,
) -> Any | ExecutionTraceResponseSchema | None:
    """Get execution trace

     List every model call, tool attempt and summary of a run, in the order they
    started.

    Each attempt starts with an `input` step: the run's arguments, the user who
    started it and the trigger that did. Steps are written as the run happens,
    so a running, failed or canceled run shows every step it took. A step still in progress has status
    `running`; one
    the run never finished has `interrupted`. A retried tool shows one step per
    attempt.

    Lists the latest attempt of the run unless `attempt` names another, and its
    top-level steps unless `parent_step_id` names the delegation step whose
    nested steps to list. With `parent_step_id` and no `attempt`, the attempt
    is that step's own, so a step with `has_children` can be followed as it is.
    `type` narrows the page to those step types. Filters compose as AND.

    `recorded` is false when the run has no recorded attempt: for a run from
    before the trace was recorded, whose steps are rebuilt from its
    conversation, and for one that never started.

    Users can only access executions within their organisation. An unknown
    execution, one of another organisation, and a `parent_step_id` that is not
    one of this run's steps all return 404.

    Args:
        execution_id (int):
        cursor (int | None | Unset): Pass the previous page's `next_cursor` to read the next page.
            Omit to start from the run's first step
        limit (int | Unset): Maximum number of steps to return Default: 25.
        attempt (int | None | Unset): Which attempt of the run to list, from 1. Omit for the
            latest, or with `parent_step_id`, for that step's attempt. Ignored for a run from before
            the trace, which has one
        parent_step_id (int | None | Unset): List the steps nested under this step, such as a
            delegation's sub-agent steps. Omit for the run's top-level steps
        type_ (list[TraceStepType] | None | Unset): Only list steps of these types. Repeat to list
            several

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ExecutionTraceResponseSchema
    """

    return sync_detailed(
        execution_id=execution_id,
        client=client,
        cursor=cursor,
        limit=limit,
        attempt=attempt,
        parent_step_id=parent_step_id,
        type_=type_,
    ).parsed


async def asyncio_detailed(
    execution_id: int,
    *,
    client: AuthenticatedClient,
    cursor: int | None | Unset = UNSET,
    limit: int | Unset = 25,
    attempt: int | None | Unset = UNSET,
    parent_step_id: int | None | Unset = UNSET,
    type_: list[TraceStepType] | None | Unset = UNSET,
) -> Response[Any | ExecutionTraceResponseSchema]:
    """Get execution trace

     List every model call, tool attempt and summary of a run, in the order they
    started.

    Each attempt starts with an `input` step: the run's arguments, the user who
    started it and the trigger that did. Steps are written as the run happens,
    so a running, failed or canceled run shows every step it took. A step still in progress has status
    `running`; one
    the run never finished has `interrupted`. A retried tool shows one step per
    attempt.

    Lists the latest attempt of the run unless `attempt` names another, and its
    top-level steps unless `parent_step_id` names the delegation step whose
    nested steps to list. With `parent_step_id` and no `attempt`, the attempt
    is that step's own, so a step with `has_children` can be followed as it is.
    `type` narrows the page to those step types. Filters compose as AND.

    `recorded` is false when the run has no recorded attempt: for a run from
    before the trace was recorded, whose steps are rebuilt from its
    conversation, and for one that never started.

    Users can only access executions within their organisation. An unknown
    execution, one of another organisation, and a `parent_step_id` that is not
    one of this run's steps all return 404.

    Args:
        execution_id (int):
        cursor (int | None | Unset): Pass the previous page's `next_cursor` to read the next page.
            Omit to start from the run's first step
        limit (int | Unset): Maximum number of steps to return Default: 25.
        attempt (int | None | Unset): Which attempt of the run to list, from 1. Omit for the
            latest, or with `parent_step_id`, for that step's attempt. Ignored for a run from before
            the trace, which has one
        parent_step_id (int | None | Unset): List the steps nested under this step, such as a
            delegation's sub-agent steps. Omit for the run's top-level steps
        type_ (list[TraceStepType] | None | Unset): Only list steps of these types. Repeat to list
            several

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ExecutionTraceResponseSchema]
    """

    kwargs = _get_kwargs(
        execution_id=execution_id,
        cursor=cursor,
        limit=limit,
        attempt=attempt,
        parent_step_id=parent_step_id,
        type_=type_,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    execution_id: int,
    *,
    client: AuthenticatedClient,
    cursor: int | None | Unset = UNSET,
    limit: int | Unset = 25,
    attempt: int | None | Unset = UNSET,
    parent_step_id: int | None | Unset = UNSET,
    type_: list[TraceStepType] | None | Unset = UNSET,
) -> Any | ExecutionTraceResponseSchema | None:
    """Get execution trace

     List every model call, tool attempt and summary of a run, in the order they
    started.

    Each attempt starts with an `input` step: the run's arguments, the user who
    started it and the trigger that did. Steps are written as the run happens,
    so a running, failed or canceled run shows every step it took. A step still in progress has status
    `running`; one
    the run never finished has `interrupted`. A retried tool shows one step per
    attempt.

    Lists the latest attempt of the run unless `attempt` names another, and its
    top-level steps unless `parent_step_id` names the delegation step whose
    nested steps to list. With `parent_step_id` and no `attempt`, the attempt
    is that step's own, so a step with `has_children` can be followed as it is.
    `type` narrows the page to those step types. Filters compose as AND.

    `recorded` is false when the run has no recorded attempt: for a run from
    before the trace was recorded, whose steps are rebuilt from its
    conversation, and for one that never started.

    Users can only access executions within their organisation. An unknown
    execution, one of another organisation, and a `parent_step_id` that is not
    one of this run's steps all return 404.

    Args:
        execution_id (int):
        cursor (int | None | Unset): Pass the previous page's `next_cursor` to read the next page.
            Omit to start from the run's first step
        limit (int | Unset): Maximum number of steps to return Default: 25.
        attempt (int | None | Unset): Which attempt of the run to list, from 1. Omit for the
            latest, or with `parent_step_id`, for that step's attempt. Ignored for a run from before
            the trace, which has one
        parent_step_id (int | None | Unset): List the steps nested under this step, such as a
            delegation's sub-agent steps. Omit for the run's top-level steps
        type_ (list[TraceStepType] | None | Unset): Only list steps of these types. Repeat to list
            several

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ExecutionTraceResponseSchema
    """

    return (
        await asyncio_detailed(
            execution_id=execution_id,
            client=client,
            cursor=cursor,
            limit=limit,
            attempt=attempt,
            parent_step_id=parent_step_id,
            type_=type_,
        )
    ).parsed
