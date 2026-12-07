from http import HTTPStatus
from typing import Any, cast
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.execution_list_response_schema import ExecutionListResponseSchema
from ...models.execution_status import ExecutionStatus
from ...models.trigger_type import TriggerType
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    skip: int | Unset = 0,
    limit: int | Unset = 25,
    agent_id: int | None | Unset = UNSET,
    status: list[ExecutionStatus] | None | Unset = UNSET,
    id: list[int] | None | Unset = UNSET,
    created_by: list[UUID] | None | Unset = UNSET,
    trigger_definition_id: list[UUID] | None | Unset = UNSET,
    trigger_type: list[TriggerType] | None | Unset = UNSET,
    duration_min: int | None | Unset = UNSET,
    duration_max: int | None | Unset = UNSET,
    credits_min: float | None | str | Unset = UNSET,
    credits_max: float | None | str | Unset = UNSET,
    search: None | str | Unset = UNSET,
    daterange: None | str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["skip"] = skip

    params["limit"] = limit

    json_agent_id: int | None | Unset
    if isinstance(agent_id, Unset):
        json_agent_id = UNSET
    else:
        json_agent_id = agent_id
    params["agent_id"] = json_agent_id

    json_status: list[str] | None | Unset
    if isinstance(status, Unset):
        json_status = UNSET
    elif isinstance(status, list):
        json_status = []
        for status_type_0_item_data in status:
            status_type_0_item = status_type_0_item_data.value
            json_status.append(status_type_0_item)

    else:
        json_status = status
    params["status"] = json_status

    json_id: list[int] | None | Unset
    if isinstance(id, Unset):
        json_id = UNSET
    elif isinstance(id, list):
        json_id = id

    else:
        json_id = id
    params["id"] = json_id

    json_created_by: list[str] | None | Unset
    if isinstance(created_by, Unset):
        json_created_by = UNSET
    elif isinstance(created_by, list):
        json_created_by = []
        for created_by_type_0_item_data in created_by:
            created_by_type_0_item = str(created_by_type_0_item_data)
            json_created_by.append(created_by_type_0_item)

    else:
        json_created_by = created_by
    params["created_by"] = json_created_by

    json_trigger_definition_id: list[str] | None | Unset
    if isinstance(trigger_definition_id, Unset):
        json_trigger_definition_id = UNSET
    elif isinstance(trigger_definition_id, list):
        json_trigger_definition_id = []
        for trigger_definition_id_type_0_item_data in trigger_definition_id:
            trigger_definition_id_type_0_item = str(
                trigger_definition_id_type_0_item_data
            )
            json_trigger_definition_id.append(trigger_definition_id_type_0_item)

    else:
        json_trigger_definition_id = trigger_definition_id
    params["trigger_definition_id"] = json_trigger_definition_id

    json_trigger_type: list[str] | None | Unset
    if isinstance(trigger_type, Unset):
        json_trigger_type = UNSET
    elif isinstance(trigger_type, list):
        json_trigger_type = []
        for trigger_type_type_0_item_data in trigger_type:
            trigger_type_type_0_item = trigger_type_type_0_item_data.value
            json_trigger_type.append(trigger_type_type_0_item)

    else:
        json_trigger_type = trigger_type
    params["trigger_type"] = json_trigger_type

    json_duration_min: int | None | Unset
    if isinstance(duration_min, Unset):
        json_duration_min = UNSET
    else:
        json_duration_min = duration_min
    params["duration_min"] = json_duration_min

    json_duration_max: int | None | Unset
    if isinstance(duration_max, Unset):
        json_duration_max = UNSET
    else:
        json_duration_max = duration_max
    params["duration_max"] = json_duration_max

    json_credits_min: float | None | str | Unset
    if isinstance(credits_min, Unset):
        json_credits_min = UNSET
    else:
        json_credits_min = credits_min
    params["credits_min"] = json_credits_min

    json_credits_max: float | None | str | Unset
    if isinstance(credits_max, Unset):
        json_credits_max = UNSET
    else:
        json_credits_max = credits_max
    params["credits_max"] = json_credits_max

    json_search: None | str | Unset
    if isinstance(search, Unset):
        json_search = UNSET
    else:
        json_search = search
    params["search"] = json_search

    json_daterange: None | str | Unset
    if isinstance(daterange, Unset):
        json_daterange = UNSET
    else:
        json_daterange = daterange
    params["daterange"] = json_daterange

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/executions/",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | ExecutionListResponseSchema | None:
    if response.status_code == 200:
        response_200 = ExecutionListResponseSchema.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 401:
        response_401 = cast(Any, None)
        return response_401

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Any | ExecutionListResponseSchema]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    skip: int | Unset = 0,
    limit: int | Unset = 25,
    agent_id: int | None | Unset = UNSET,
    status: list[ExecutionStatus] | None | Unset = UNSET,
    id: list[int] | None | Unset = UNSET,
    created_by: list[UUID] | None | Unset = UNSET,
    trigger_definition_id: list[UUID] | None | Unset = UNSET,
    trigger_type: list[TriggerType] | None | Unset = UNSET,
    duration_min: int | None | Unset = UNSET,
    duration_max: int | None | Unset = UNSET,
    credits_min: float | None | str | Unset = UNSET,
    credits_max: float | None | str | Unset = UNSET,
    search: None | str | Unset = UNSET,
    daterange: None | str | Unset = UNSET,
) -> Response[Any | ExecutionListResponseSchema]:
    """List Executions

     List agent executions available to the current user within their organisation.

    Supports pagination via `skip` and `limit`, and filtering by `agent_id`, `status`, `id`,
    `created_by`, `trigger_definition_id`, `trigger_type`, `duration_min`/`duration_max`,
    `credits_min`/`credits_max`, `search` and `daterange`. Filters compose as AND: when several
    are supplied, the result set is the intersection.
    * If `agent_id` is provided, only executions of that agent will be returned.
    * If one or more `status` values are provided, only executions with those statuses will be returned.
    * If one or more `id` values are provided, only executions with those execution IDs will be
      returned; IDs outside the caller's organisation (or, for members, outside their own
      executions) are silently skipped rather than reported as missing.
    * If one or more `created_by` user IDs are provided, only executions created by those users
      will be returned. This narrows what the caller may already see, it never widens it: a member
      is always restricted to their own executions, so filtering by anyone else returns an empty
      list.
    * If one or more `trigger_definition_id` values are provided, only executions started by those
      trigger definitions will be returned. These are definition IDs — the kind of trigger, as
      listed by `GET /triggers/definitions` — not the IDs of individual triggers bound to an agent,
      so filtering by the scheduler's daily definition returns the runs of every daily schedule.
      Only runs that recorded an origin can match, so an execution with no trigger behind it is
      never returned by any value of this filter: that covers executions created before the
      platform began recording the origin, and the runs of the organisation's own system agents,
      which the platform starts directly rather than through a trigger.
    * If one or more `trigger_type` values are provided, only executions whose trigger
      provenance buckets into one of those types are returned (see `TriggerType`).
    * If `duration_min`/`duration_max` are provided, only executions whose duration (seconds)
      falls within that range are returned; executions with no recorded duration never match.
    * If `credits_min`/`credits_max` are provided, only executions whose total consumed
      credits fall within that range are returned; executions with no recorded credit spend
      never match.
    * If `search` is provided, only executions whose ID contains it as a substring are returned.
    * If `daterange` is provided (e.g. `2026-01-01,2026-12-31`, `2026-01-01,` or `,2026-12-31`),
      only executions started within that range are returned; executions that have not started
      yet never match. Results are then ordered by start time, newest first.
    * Without `daterange`, results are ordered by creation time, newest first.
    * If no filter is provided, all executions available to the user will be returned (subject to
      pagination).

    Args:
        skip (int | Unset): Number of items to skip Default: 0.
        limit (int | Unset): Maximum number of items to return Default: 25.
        agent_id (int | None | Unset): Filter executions by the agent ID they belong to
        status (list[ExecutionStatus] | None | Unset): Filter executions by one or more statuses
        id (list[int] | None | Unset): Filter executions by execution ID (repeat the parameter for
            multiple)
        created_by (list[UUID] | None | Unset): Filter executions by the ID of the user who
            created them (repeat the parameter for multiple)
        trigger_definition_id (list[UUID] | None | Unset): Filter executions by the trigger
            definition that started them, as listed by GET /triggers/definitions (repeat the parameter
            for multiple)
        trigger_type (list[TriggerType] | None | Unset): Filter executions by the coarse type of
            trigger that started them (repeat the parameter for multiple). Pass UNKNOWN to include
            executions with no recorded trigger provenance.
        duration_min (int | None | Unset): Filter executions whose duration (seconds) is at least
            this value. Executions with no recorded duration never match.
        duration_max (int | None | Unset): Filter executions whose duration (seconds) is at most
            this value. Executions with no recorded duration never match.
        credits_min (float | None | str | Unset): Filter executions whose total consumed credits
            are at least this value. Executions with no recorded credit spend never match.
        credits_max (float | None | str | Unset): Filter executions whose total consumed credits
            are at most this value. Executions with no recorded credit spend never match.
        search (None | str | Unset): Case-sensitive substring filter on the execution ID.
        daterange (None | str | Unset): Filter executions by start date, as 'start,end' (ISO 8601
            dates). Either part can be omitted, e.g. '2024-01-01,2024-12-31', '2024-01-01,' or
            ',2024-12-31'. A single date without a comma (e.g. '2024-01-01') is also accepted.
            Executions that have not started yet never match.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ExecutionListResponseSchema]
    """

    kwargs = _get_kwargs(
        skip=skip,
        limit=limit,
        agent_id=agent_id,
        status=status,
        id=id,
        created_by=created_by,
        trigger_definition_id=trigger_definition_id,
        trigger_type=trigger_type,
        duration_min=duration_min,
        duration_max=duration_max,
        credits_min=credits_min,
        credits_max=credits_max,
        search=search,
        daterange=daterange,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    skip: int | Unset = 0,
    limit: int | Unset = 25,
    agent_id: int | None | Unset = UNSET,
    status: list[ExecutionStatus] | None | Unset = UNSET,
    id: list[int] | None | Unset = UNSET,
    created_by: list[UUID] | None | Unset = UNSET,
    trigger_definition_id: list[UUID] | None | Unset = UNSET,
    trigger_type: list[TriggerType] | None | Unset = UNSET,
    duration_min: int | None | Unset = UNSET,
    duration_max: int | None | Unset = UNSET,
    credits_min: float | None | str | Unset = UNSET,
    credits_max: float | None | str | Unset = UNSET,
    search: None | str | Unset = UNSET,
    daterange: None | str | Unset = UNSET,
) -> Any | ExecutionListResponseSchema | None:
    """List Executions

     List agent executions available to the current user within their organisation.

    Supports pagination via `skip` and `limit`, and filtering by `agent_id`, `status`, `id`,
    `created_by`, `trigger_definition_id`, `trigger_type`, `duration_min`/`duration_max`,
    `credits_min`/`credits_max`, `search` and `daterange`. Filters compose as AND: when several
    are supplied, the result set is the intersection.
    * If `agent_id` is provided, only executions of that agent will be returned.
    * If one or more `status` values are provided, only executions with those statuses will be returned.
    * If one or more `id` values are provided, only executions with those execution IDs will be
      returned; IDs outside the caller's organisation (or, for members, outside their own
      executions) are silently skipped rather than reported as missing.
    * If one or more `created_by` user IDs are provided, only executions created by those users
      will be returned. This narrows what the caller may already see, it never widens it: a member
      is always restricted to their own executions, so filtering by anyone else returns an empty
      list.
    * If one or more `trigger_definition_id` values are provided, only executions started by those
      trigger definitions will be returned. These are definition IDs — the kind of trigger, as
      listed by `GET /triggers/definitions` — not the IDs of individual triggers bound to an agent,
      so filtering by the scheduler's daily definition returns the runs of every daily schedule.
      Only runs that recorded an origin can match, so an execution with no trigger behind it is
      never returned by any value of this filter: that covers executions created before the
      platform began recording the origin, and the runs of the organisation's own system agents,
      which the platform starts directly rather than through a trigger.
    * If one or more `trigger_type` values are provided, only executions whose trigger
      provenance buckets into one of those types are returned (see `TriggerType`).
    * If `duration_min`/`duration_max` are provided, only executions whose duration (seconds)
      falls within that range are returned; executions with no recorded duration never match.
    * If `credits_min`/`credits_max` are provided, only executions whose total consumed
      credits fall within that range are returned; executions with no recorded credit spend
      never match.
    * If `search` is provided, only executions whose ID contains it as a substring are returned.
    * If `daterange` is provided (e.g. `2026-01-01,2026-12-31`, `2026-01-01,` or `,2026-12-31`),
      only executions started within that range are returned; executions that have not started
      yet never match. Results are then ordered by start time, newest first.
    * Without `daterange`, results are ordered by creation time, newest first.
    * If no filter is provided, all executions available to the user will be returned (subject to
      pagination).

    Args:
        skip (int | Unset): Number of items to skip Default: 0.
        limit (int | Unset): Maximum number of items to return Default: 25.
        agent_id (int | None | Unset): Filter executions by the agent ID they belong to
        status (list[ExecutionStatus] | None | Unset): Filter executions by one or more statuses
        id (list[int] | None | Unset): Filter executions by execution ID (repeat the parameter for
            multiple)
        created_by (list[UUID] | None | Unset): Filter executions by the ID of the user who
            created them (repeat the parameter for multiple)
        trigger_definition_id (list[UUID] | None | Unset): Filter executions by the trigger
            definition that started them, as listed by GET /triggers/definitions (repeat the parameter
            for multiple)
        trigger_type (list[TriggerType] | None | Unset): Filter executions by the coarse type of
            trigger that started them (repeat the parameter for multiple). Pass UNKNOWN to include
            executions with no recorded trigger provenance.
        duration_min (int | None | Unset): Filter executions whose duration (seconds) is at least
            this value. Executions with no recorded duration never match.
        duration_max (int | None | Unset): Filter executions whose duration (seconds) is at most
            this value. Executions with no recorded duration never match.
        credits_min (float | None | str | Unset): Filter executions whose total consumed credits
            are at least this value. Executions with no recorded credit spend never match.
        credits_max (float | None | str | Unset): Filter executions whose total consumed credits
            are at most this value. Executions with no recorded credit spend never match.
        search (None | str | Unset): Case-sensitive substring filter on the execution ID.
        daterange (None | str | Unset): Filter executions by start date, as 'start,end' (ISO 8601
            dates). Either part can be omitted, e.g. '2024-01-01,2024-12-31', '2024-01-01,' or
            ',2024-12-31'. A single date without a comma (e.g. '2024-01-01') is also accepted.
            Executions that have not started yet never match.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ExecutionListResponseSchema
    """

    return sync_detailed(
        client=client,
        skip=skip,
        limit=limit,
        agent_id=agent_id,
        status=status,
        id=id,
        created_by=created_by,
        trigger_definition_id=trigger_definition_id,
        trigger_type=trigger_type,
        duration_min=duration_min,
        duration_max=duration_max,
        credits_min=credits_min,
        credits_max=credits_max,
        search=search,
        daterange=daterange,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    skip: int | Unset = 0,
    limit: int | Unset = 25,
    agent_id: int | None | Unset = UNSET,
    status: list[ExecutionStatus] | None | Unset = UNSET,
    id: list[int] | None | Unset = UNSET,
    created_by: list[UUID] | None | Unset = UNSET,
    trigger_definition_id: list[UUID] | None | Unset = UNSET,
    trigger_type: list[TriggerType] | None | Unset = UNSET,
    duration_min: int | None | Unset = UNSET,
    duration_max: int | None | Unset = UNSET,
    credits_min: float | None | str | Unset = UNSET,
    credits_max: float | None | str | Unset = UNSET,
    search: None | str | Unset = UNSET,
    daterange: None | str | Unset = UNSET,
) -> Response[Any | ExecutionListResponseSchema]:
    """List Executions

     List agent executions available to the current user within their organisation.

    Supports pagination via `skip` and `limit`, and filtering by `agent_id`, `status`, `id`,
    `created_by`, `trigger_definition_id`, `trigger_type`, `duration_min`/`duration_max`,
    `credits_min`/`credits_max`, `search` and `daterange`. Filters compose as AND: when several
    are supplied, the result set is the intersection.
    * If `agent_id` is provided, only executions of that agent will be returned.
    * If one or more `status` values are provided, only executions with those statuses will be returned.
    * If one or more `id` values are provided, only executions with those execution IDs will be
      returned; IDs outside the caller's organisation (or, for members, outside their own
      executions) are silently skipped rather than reported as missing.
    * If one or more `created_by` user IDs are provided, only executions created by those users
      will be returned. This narrows what the caller may already see, it never widens it: a member
      is always restricted to their own executions, so filtering by anyone else returns an empty
      list.
    * If one or more `trigger_definition_id` values are provided, only executions started by those
      trigger definitions will be returned. These are definition IDs — the kind of trigger, as
      listed by `GET /triggers/definitions` — not the IDs of individual triggers bound to an agent,
      so filtering by the scheduler's daily definition returns the runs of every daily schedule.
      Only runs that recorded an origin can match, so an execution with no trigger behind it is
      never returned by any value of this filter: that covers executions created before the
      platform began recording the origin, and the runs of the organisation's own system agents,
      which the platform starts directly rather than through a trigger.
    * If one or more `trigger_type` values are provided, only executions whose trigger
      provenance buckets into one of those types are returned (see `TriggerType`).
    * If `duration_min`/`duration_max` are provided, only executions whose duration (seconds)
      falls within that range are returned; executions with no recorded duration never match.
    * If `credits_min`/`credits_max` are provided, only executions whose total consumed
      credits fall within that range are returned; executions with no recorded credit spend
      never match.
    * If `search` is provided, only executions whose ID contains it as a substring are returned.
    * If `daterange` is provided (e.g. `2026-01-01,2026-12-31`, `2026-01-01,` or `,2026-12-31`),
      only executions started within that range are returned; executions that have not started
      yet never match. Results are then ordered by start time, newest first.
    * Without `daterange`, results are ordered by creation time, newest first.
    * If no filter is provided, all executions available to the user will be returned (subject to
      pagination).

    Args:
        skip (int | Unset): Number of items to skip Default: 0.
        limit (int | Unset): Maximum number of items to return Default: 25.
        agent_id (int | None | Unset): Filter executions by the agent ID they belong to
        status (list[ExecutionStatus] | None | Unset): Filter executions by one or more statuses
        id (list[int] | None | Unset): Filter executions by execution ID (repeat the parameter for
            multiple)
        created_by (list[UUID] | None | Unset): Filter executions by the ID of the user who
            created them (repeat the parameter for multiple)
        trigger_definition_id (list[UUID] | None | Unset): Filter executions by the trigger
            definition that started them, as listed by GET /triggers/definitions (repeat the parameter
            for multiple)
        trigger_type (list[TriggerType] | None | Unset): Filter executions by the coarse type of
            trigger that started them (repeat the parameter for multiple). Pass UNKNOWN to include
            executions with no recorded trigger provenance.
        duration_min (int | None | Unset): Filter executions whose duration (seconds) is at least
            this value. Executions with no recorded duration never match.
        duration_max (int | None | Unset): Filter executions whose duration (seconds) is at most
            this value. Executions with no recorded duration never match.
        credits_min (float | None | str | Unset): Filter executions whose total consumed credits
            are at least this value. Executions with no recorded credit spend never match.
        credits_max (float | None | str | Unset): Filter executions whose total consumed credits
            are at most this value. Executions with no recorded credit spend never match.
        search (None | str | Unset): Case-sensitive substring filter on the execution ID.
        daterange (None | str | Unset): Filter executions by start date, as 'start,end' (ISO 8601
            dates). Either part can be omitted, e.g. '2024-01-01,2024-12-31', '2024-01-01,' or
            ',2024-12-31'. A single date without a comma (e.g. '2024-01-01') is also accepted.
            Executions that have not started yet never match.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ExecutionListResponseSchema]
    """

    kwargs = _get_kwargs(
        skip=skip,
        limit=limit,
        agent_id=agent_id,
        status=status,
        id=id,
        created_by=created_by,
        trigger_definition_id=trigger_definition_id,
        trigger_type=trigger_type,
        duration_min=duration_min,
        duration_max=duration_max,
        credits_min=credits_min,
        credits_max=credits_max,
        search=search,
        daterange=daterange,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    skip: int | Unset = 0,
    limit: int | Unset = 25,
    agent_id: int | None | Unset = UNSET,
    status: list[ExecutionStatus] | None | Unset = UNSET,
    id: list[int] | None | Unset = UNSET,
    created_by: list[UUID] | None | Unset = UNSET,
    trigger_definition_id: list[UUID] | None | Unset = UNSET,
    trigger_type: list[TriggerType] | None | Unset = UNSET,
    duration_min: int | None | Unset = UNSET,
    duration_max: int | None | Unset = UNSET,
    credits_min: float | None | str | Unset = UNSET,
    credits_max: float | None | str | Unset = UNSET,
    search: None | str | Unset = UNSET,
    daterange: None | str | Unset = UNSET,
) -> Any | ExecutionListResponseSchema | None:
    """List Executions

     List agent executions available to the current user within their organisation.

    Supports pagination via `skip` and `limit`, and filtering by `agent_id`, `status`, `id`,
    `created_by`, `trigger_definition_id`, `trigger_type`, `duration_min`/`duration_max`,
    `credits_min`/`credits_max`, `search` and `daterange`. Filters compose as AND: when several
    are supplied, the result set is the intersection.
    * If `agent_id` is provided, only executions of that agent will be returned.
    * If one or more `status` values are provided, only executions with those statuses will be returned.
    * If one or more `id` values are provided, only executions with those execution IDs will be
      returned; IDs outside the caller's organisation (or, for members, outside their own
      executions) are silently skipped rather than reported as missing.
    * If one or more `created_by` user IDs are provided, only executions created by those users
      will be returned. This narrows what the caller may already see, it never widens it: a member
      is always restricted to their own executions, so filtering by anyone else returns an empty
      list.
    * If one or more `trigger_definition_id` values are provided, only executions started by those
      trigger definitions will be returned. These are definition IDs — the kind of trigger, as
      listed by `GET /triggers/definitions` — not the IDs of individual triggers bound to an agent,
      so filtering by the scheduler's daily definition returns the runs of every daily schedule.
      Only runs that recorded an origin can match, so an execution with no trigger behind it is
      never returned by any value of this filter: that covers executions created before the
      platform began recording the origin, and the runs of the organisation's own system agents,
      which the platform starts directly rather than through a trigger.
    * If one or more `trigger_type` values are provided, only executions whose trigger
      provenance buckets into one of those types are returned (see `TriggerType`).
    * If `duration_min`/`duration_max` are provided, only executions whose duration (seconds)
      falls within that range are returned; executions with no recorded duration never match.
    * If `credits_min`/`credits_max` are provided, only executions whose total consumed
      credits fall within that range are returned; executions with no recorded credit spend
      never match.
    * If `search` is provided, only executions whose ID contains it as a substring are returned.
    * If `daterange` is provided (e.g. `2026-01-01,2026-12-31`, `2026-01-01,` or `,2026-12-31`),
      only executions started within that range are returned; executions that have not started
      yet never match. Results are then ordered by start time, newest first.
    * Without `daterange`, results are ordered by creation time, newest first.
    * If no filter is provided, all executions available to the user will be returned (subject to
      pagination).

    Args:
        skip (int | Unset): Number of items to skip Default: 0.
        limit (int | Unset): Maximum number of items to return Default: 25.
        agent_id (int | None | Unset): Filter executions by the agent ID they belong to
        status (list[ExecutionStatus] | None | Unset): Filter executions by one or more statuses
        id (list[int] | None | Unset): Filter executions by execution ID (repeat the parameter for
            multiple)
        created_by (list[UUID] | None | Unset): Filter executions by the ID of the user who
            created them (repeat the parameter for multiple)
        trigger_definition_id (list[UUID] | None | Unset): Filter executions by the trigger
            definition that started them, as listed by GET /triggers/definitions (repeat the parameter
            for multiple)
        trigger_type (list[TriggerType] | None | Unset): Filter executions by the coarse type of
            trigger that started them (repeat the parameter for multiple). Pass UNKNOWN to include
            executions with no recorded trigger provenance.
        duration_min (int | None | Unset): Filter executions whose duration (seconds) is at least
            this value. Executions with no recorded duration never match.
        duration_max (int | None | Unset): Filter executions whose duration (seconds) is at most
            this value. Executions with no recorded duration never match.
        credits_min (float | None | str | Unset): Filter executions whose total consumed credits
            are at least this value. Executions with no recorded credit spend never match.
        credits_max (float | None | str | Unset): Filter executions whose total consumed credits
            are at most this value. Executions with no recorded credit spend never match.
        search (None | str | Unset): Case-sensitive substring filter on the execution ID.
        daterange (None | str | Unset): Filter executions by start date, as 'start,end' (ISO 8601
            dates). Either part can be omitted, e.g. '2024-01-01,2024-12-31', '2024-01-01,' or
            ',2024-12-31'. A single date without a comma (e.g. '2024-01-01') is also accepted.
            Executions that have not started yet never match.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ExecutionListResponseSchema
    """

    return (
        await asyncio_detailed(
            client=client,
            skip=skip,
            limit=limit,
            agent_id=agent_id,
            status=status,
            id=id,
            created_by=created_by,
            trigger_definition_id=trigger_definition_id,
            trigger_type=trigger_type,
            duration_min=duration_min,
            duration_max=duration_max,
            credits_min=credits_min,
            credits_max=credits_max,
            search=search,
            daterange=daterange,
        )
    ).parsed
