from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.evaluation_target_detail_response_schema import (
    EvaluationTargetDetailResponseSchema,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    agent_id: int,
    target_id: int,
    *,
    organisation_id: int | None | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_organisation_id: int | None | Unset
    if isinstance(organisation_id, Unset):
        json_organisation_id = UNSET
    else:
        json_organisation_id = organisation_id
    params["organisation_id"] = json_organisation_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/agents/{agent_id}/evaluations/targets/{target_id}".format(
            agent_id=quote(str(agent_id), safe=""),
            target_id=quote(str(target_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | EvaluationTargetDetailResponseSchema | None:
    if response.status_code == 200:
        response_200 = EvaluationTargetDetailResponseSchema.from_dict(response.json())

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
) -> Response[Any | EvaluationTargetDetailResponseSchema]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    agent_id: int,
    target_id: int,
    *,
    client: AuthenticatedClient,
    organisation_id: int | None | Unset = UNSET,
) -> Response[Any | EvaluationTargetDetailResponseSchema]:
    """Get Agent Evaluation Target

     Get one evaluation target and every per-metric result computed for it.

    404s when the target doesn't exist or doesn't belong to `agent_id`
    (including a target that belongs to a different organisation's agent).

    Requires platform administration role (admin or owner).

    Args:
        agent_id (int):
        target_id (int):
        organisation_id (int | None | Unset): Organisation ID. Defaults to the caller's own
            organisation. Superusers may specify any organisation.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | EvaluationTargetDetailResponseSchema]
    """

    kwargs = _get_kwargs(
        agent_id=agent_id,
        target_id=target_id,
        organisation_id=organisation_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    agent_id: int,
    target_id: int,
    *,
    client: AuthenticatedClient,
    organisation_id: int | None | Unset = UNSET,
) -> Any | EvaluationTargetDetailResponseSchema | None:
    """Get Agent Evaluation Target

     Get one evaluation target and every per-metric result computed for it.

    404s when the target doesn't exist or doesn't belong to `agent_id`
    (including a target that belongs to a different organisation's agent).

    Requires platform administration role (admin or owner).

    Args:
        agent_id (int):
        target_id (int):
        organisation_id (int | None | Unset): Organisation ID. Defaults to the caller's own
            organisation. Superusers may specify any organisation.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | EvaluationTargetDetailResponseSchema
    """

    return sync_detailed(
        agent_id=agent_id,
        target_id=target_id,
        client=client,
        organisation_id=organisation_id,
    ).parsed


async def asyncio_detailed(
    agent_id: int,
    target_id: int,
    *,
    client: AuthenticatedClient,
    organisation_id: int | None | Unset = UNSET,
) -> Response[Any | EvaluationTargetDetailResponseSchema]:
    """Get Agent Evaluation Target

     Get one evaluation target and every per-metric result computed for it.

    404s when the target doesn't exist or doesn't belong to `agent_id`
    (including a target that belongs to a different organisation's agent).

    Requires platform administration role (admin or owner).

    Args:
        agent_id (int):
        target_id (int):
        organisation_id (int | None | Unset): Organisation ID. Defaults to the caller's own
            organisation. Superusers may specify any organisation.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | EvaluationTargetDetailResponseSchema]
    """

    kwargs = _get_kwargs(
        agent_id=agent_id,
        target_id=target_id,
        organisation_id=organisation_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    agent_id: int,
    target_id: int,
    *,
    client: AuthenticatedClient,
    organisation_id: int | None | Unset = UNSET,
) -> Any | EvaluationTargetDetailResponseSchema | None:
    """Get Agent Evaluation Target

     Get one evaluation target and every per-metric result computed for it.

    404s when the target doesn't exist or doesn't belong to `agent_id`
    (including a target that belongs to a different organisation's agent).

    Requires platform administration role (admin or owner).

    Args:
        agent_id (int):
        target_id (int):
        organisation_id (int | None | Unset): Organisation ID. Defaults to the caller's own
            organisation. Superusers may specify any organisation.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | EvaluationTargetDetailResponseSchema
    """

    return (
        await asyncio_detailed(
            agent_id=agent_id,
            target_id=target_id,
            client=client,
            organisation_id=organisation_id,
        )
    ).parsed
