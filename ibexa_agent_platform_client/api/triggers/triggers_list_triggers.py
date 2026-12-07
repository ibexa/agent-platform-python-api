from http import HTTPStatus
from typing import Any, cast
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.trigger_list_response_schema import TriggerListResponseSchema
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    skip: int | Unset = 0,
    limit: int | Unset = 25,
    definition_id: None | Unset | UUID = UNSET,
    agent_id: int | None | Unset = UNSET,
    is_active: bool | None | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["skip"] = skip

    params["limit"] = limit

    json_definition_id: None | str | Unset
    if isinstance(definition_id, Unset):
        json_definition_id = UNSET
    elif isinstance(definition_id, UUID):
        json_definition_id = str(definition_id)
    else:
        json_definition_id = definition_id
    params["definition_id"] = json_definition_id

    json_agent_id: int | None | Unset
    if isinstance(agent_id, Unset):
        json_agent_id = UNSET
    else:
        json_agent_id = agent_id
    params["agent_id"] = json_agent_id

    json_is_active: bool | None | Unset
    if isinstance(is_active, Unset):
        json_is_active = UNSET
    else:
        json_is_active = is_active
    params["is_active"] = json_is_active

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/triggers/",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | TriggerListResponseSchema | None:
    if response.status_code == 200:
        response_200 = TriggerListResponseSchema.from_dict(response.json())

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
) -> Response[Any | TriggerListResponseSchema]:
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
    definition_id: None | Unset | UUID = UNSET,
    agent_id: int | None | Unset = UNSET,
    is_active: bool | None | Unset = UNSET,
) -> Response[Any | TriggerListResponseSchema]:
    """List Triggers

     List triggers in the caller's organisation, optionally filtered.

    Supports pagination via `skip` and `limit`, and filtering by
    `definition_id`, `agent_id`, and `is_active`. Filters compose: when
    multiple are supplied, the result set is the intersection.

    Args:
        skip (int | Unset): Number of items to skip Default: 0.
        limit (int | Unset): Maximum number of items to return Default: 25.
        definition_id (None | Unset | UUID): Filter triggers by definition id
        agent_id (int | None | Unset): Filter triggers by agent ID
        is_active (bool | None | Unset): Filter triggers by active status

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | TriggerListResponseSchema]
    """

    kwargs = _get_kwargs(
        skip=skip,
        limit=limit,
        definition_id=definition_id,
        agent_id=agent_id,
        is_active=is_active,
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
    definition_id: None | Unset | UUID = UNSET,
    agent_id: int | None | Unset = UNSET,
    is_active: bool | None | Unset = UNSET,
) -> Any | TriggerListResponseSchema | None:
    """List Triggers

     List triggers in the caller's organisation, optionally filtered.

    Supports pagination via `skip` and `limit`, and filtering by
    `definition_id`, `agent_id`, and `is_active`. Filters compose: when
    multiple are supplied, the result set is the intersection.

    Args:
        skip (int | Unset): Number of items to skip Default: 0.
        limit (int | Unset): Maximum number of items to return Default: 25.
        definition_id (None | Unset | UUID): Filter triggers by definition id
        agent_id (int | None | Unset): Filter triggers by agent ID
        is_active (bool | None | Unset): Filter triggers by active status

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | TriggerListResponseSchema
    """

    return sync_detailed(
        client=client,
        skip=skip,
        limit=limit,
        definition_id=definition_id,
        agent_id=agent_id,
        is_active=is_active,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    skip: int | Unset = 0,
    limit: int | Unset = 25,
    definition_id: None | Unset | UUID = UNSET,
    agent_id: int | None | Unset = UNSET,
    is_active: bool | None | Unset = UNSET,
) -> Response[Any | TriggerListResponseSchema]:
    """List Triggers

     List triggers in the caller's organisation, optionally filtered.

    Supports pagination via `skip` and `limit`, and filtering by
    `definition_id`, `agent_id`, and `is_active`. Filters compose: when
    multiple are supplied, the result set is the intersection.

    Args:
        skip (int | Unset): Number of items to skip Default: 0.
        limit (int | Unset): Maximum number of items to return Default: 25.
        definition_id (None | Unset | UUID): Filter triggers by definition id
        agent_id (int | None | Unset): Filter triggers by agent ID
        is_active (bool | None | Unset): Filter triggers by active status

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | TriggerListResponseSchema]
    """

    kwargs = _get_kwargs(
        skip=skip,
        limit=limit,
        definition_id=definition_id,
        agent_id=agent_id,
        is_active=is_active,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    skip: int | Unset = 0,
    limit: int | Unset = 25,
    definition_id: None | Unset | UUID = UNSET,
    agent_id: int | None | Unset = UNSET,
    is_active: bool | None | Unset = UNSET,
) -> Any | TriggerListResponseSchema | None:
    """List Triggers

     List triggers in the caller's organisation, optionally filtered.

    Supports pagination via `skip` and `limit`, and filtering by
    `definition_id`, `agent_id`, and `is_active`. Filters compose: when
    multiple are supplied, the result set is the intersection.

    Args:
        skip (int | Unset): Number of items to skip Default: 0.
        limit (int | Unset): Maximum number of items to return Default: 25.
        definition_id (None | Unset | UUID): Filter triggers by definition id
        agent_id (int | None | Unset): Filter triggers by agent ID
        is_active (bool | None | Unset): Filter triggers by active status

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | TriggerListResponseSchema
    """

    return (
        await asyncio_detailed(
            client=client,
            skip=skip,
            limit=limit,
            definition_id=definition_id,
            agent_id=agent_id,
            is_active=is_active,
        )
    ).parsed
