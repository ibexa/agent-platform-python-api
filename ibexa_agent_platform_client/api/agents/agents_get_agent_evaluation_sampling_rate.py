from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.evaluation_sampling_rate_response_schema import (
    EvaluationSamplingRateResponseSchema,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    agent_id: int,
    *,
    organisation_id: int | None | Unset = UNSET,
    daterange: None | str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_organisation_id: int | None | Unset
    if isinstance(organisation_id, Unset):
        json_organisation_id = UNSET
    else:
        json_organisation_id = organisation_id
    params["organisation_id"] = json_organisation_id

    json_daterange: None | str | Unset
    if isinstance(daterange, Unset):
        json_daterange = UNSET
    else:
        json_daterange = daterange
    params["daterange"] = json_daterange

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/agents/{agent_id}/evaluations/sampling-rate".format(
            agent_id=quote(str(agent_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | EvaluationSamplingRateResponseSchema | None:
    if response.status_code == 200:
        response_200 = EvaluationSamplingRateResponseSchema.from_dict(response.json())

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
) -> Response[Any | EvaluationSamplingRateResponseSchema]:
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
    organisation_id: int | None | Unset = UNSET,
    daterange: None | str | Unset = UNSET,
) -> Response[Any | EvaluationSamplingRateResponseSchema]:
    """Get Agent Evaluation Sampling Rate

     Compare the agent's configured evaluation sample_size against the
    actually observed sampling rate for the period.

    `actual_rate` is the share of the agent's executions in the period that
    ended up with an evaluation target (i.e. were not skipped by sampling),
    which can diverge from `configured_sample_size` for agents with few
    eligible runs.

    Requires platform administration role (admin or owner).

    Args:
        agent_id (int):
        organisation_id (int | None | Unset): Organisation ID. Defaults to the caller's own
            organisation. Superusers may specify any organisation.
        daterange (None | str | Unset): Date range as 'start,end' (ISO 8601 dates). Either part
            can be omitted, e.g. '2024-01-01,2024-12-31', '2024-01-01,' or ',2024-12-31'. A single
            date without a comma (e.g. '2024-01-01') is also accepted and sets date_from with an open-
            ended date_to.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | EvaluationSamplingRateResponseSchema]
    """

    kwargs = _get_kwargs(
        agent_id=agent_id,
        organisation_id=organisation_id,
        daterange=daterange,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    agent_id: int,
    *,
    client: AuthenticatedClient,
    organisation_id: int | None | Unset = UNSET,
    daterange: None | str | Unset = UNSET,
) -> Any | EvaluationSamplingRateResponseSchema | None:
    """Get Agent Evaluation Sampling Rate

     Compare the agent's configured evaluation sample_size against the
    actually observed sampling rate for the period.

    `actual_rate` is the share of the agent's executions in the period that
    ended up with an evaluation target (i.e. were not skipped by sampling),
    which can diverge from `configured_sample_size` for agents with few
    eligible runs.

    Requires platform administration role (admin or owner).

    Args:
        agent_id (int):
        organisation_id (int | None | Unset): Organisation ID. Defaults to the caller's own
            organisation. Superusers may specify any organisation.
        daterange (None | str | Unset): Date range as 'start,end' (ISO 8601 dates). Either part
            can be omitted, e.g. '2024-01-01,2024-12-31', '2024-01-01,' or ',2024-12-31'. A single
            date without a comma (e.g. '2024-01-01') is also accepted and sets date_from with an open-
            ended date_to.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | EvaluationSamplingRateResponseSchema
    """

    return sync_detailed(
        agent_id=agent_id,
        client=client,
        organisation_id=organisation_id,
        daterange=daterange,
    ).parsed


async def asyncio_detailed(
    agent_id: int,
    *,
    client: AuthenticatedClient,
    organisation_id: int | None | Unset = UNSET,
    daterange: None | str | Unset = UNSET,
) -> Response[Any | EvaluationSamplingRateResponseSchema]:
    """Get Agent Evaluation Sampling Rate

     Compare the agent's configured evaluation sample_size against the
    actually observed sampling rate for the period.

    `actual_rate` is the share of the agent's executions in the period that
    ended up with an evaluation target (i.e. were not skipped by sampling),
    which can diverge from `configured_sample_size` for agents with few
    eligible runs.

    Requires platform administration role (admin or owner).

    Args:
        agent_id (int):
        organisation_id (int | None | Unset): Organisation ID. Defaults to the caller's own
            organisation. Superusers may specify any organisation.
        daterange (None | str | Unset): Date range as 'start,end' (ISO 8601 dates). Either part
            can be omitted, e.g. '2024-01-01,2024-12-31', '2024-01-01,' or ',2024-12-31'. A single
            date without a comma (e.g. '2024-01-01') is also accepted and sets date_from with an open-
            ended date_to.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | EvaluationSamplingRateResponseSchema]
    """

    kwargs = _get_kwargs(
        agent_id=agent_id,
        organisation_id=organisation_id,
        daterange=daterange,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    agent_id: int,
    *,
    client: AuthenticatedClient,
    organisation_id: int | None | Unset = UNSET,
    daterange: None | str | Unset = UNSET,
) -> Any | EvaluationSamplingRateResponseSchema | None:
    """Get Agent Evaluation Sampling Rate

     Compare the agent's configured evaluation sample_size against the
    actually observed sampling rate for the period.

    `actual_rate` is the share of the agent's executions in the period that
    ended up with an evaluation target (i.e. were not skipped by sampling),
    which can diverge from `configured_sample_size` for agents with few
    eligible runs.

    Requires platform administration role (admin or owner).

    Args:
        agent_id (int):
        organisation_id (int | None | Unset): Organisation ID. Defaults to the caller's own
            organisation. Superusers may specify any organisation.
        daterange (None | str | Unset): Date range as 'start,end' (ISO 8601 dates). Either part
            can be omitted, e.g. '2024-01-01,2024-12-31', '2024-01-01,' or ',2024-12-31'. A single
            date without a comma (e.g. '2024-01-01') is also accepted and sets date_from with an open-
            ended date_to.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | EvaluationSamplingRateResponseSchema
    """

    return (
        await asyncio_detailed(
            agent_id=agent_id,
            client=client,
            organisation_id=organisation_id,
            daterange=daterange,
        )
    ).parsed
