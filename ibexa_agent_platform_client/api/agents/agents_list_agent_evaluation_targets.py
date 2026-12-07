from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.evaluation_outcome import EvaluationOutcome
from ...models.evaluation_target_list_response_schema import (
    EvaluationTargetListResponseSchema,
)
from ...models.evaluation_target_type import EvaluationTargetType
from ...types import UNSET, Response, Unset


def _get_kwargs(
    agent_id: int,
    *,
    organisation_id: int | None | Unset = UNSET,
    target_type: EvaluationTargetType | None | Unset = UNSET,
    outcome: EvaluationOutcome | None | Unset = UNSET,
    skip: int | Unset = 0,
    limit: int | Unset = 25,
    daterange: None | str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_organisation_id: int | None | Unset
    if isinstance(organisation_id, Unset):
        json_organisation_id = UNSET
    else:
        json_organisation_id = organisation_id
    params["organisation_id"] = json_organisation_id

    json_target_type: None | str | Unset
    if isinstance(target_type, Unset):
        json_target_type = UNSET
    elif isinstance(target_type, EvaluationTargetType):
        json_target_type = target_type.value
    else:
        json_target_type = target_type
    params["target_type"] = json_target_type

    json_outcome: None | str | Unset
    if isinstance(outcome, Unset):
        json_outcome = UNSET
    elif isinstance(outcome, EvaluationOutcome):
        json_outcome = outcome.value
    else:
        json_outcome = outcome
    params["outcome"] = json_outcome

    params["skip"] = skip

    params["limit"] = limit

    json_daterange: None | str | Unset
    if isinstance(daterange, Unset):
        json_daterange = UNSET
    else:
        json_daterange = daterange
    params["daterange"] = json_daterange

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/agents/{agent_id}/evaluations/targets".format(
            agent_id=quote(str(agent_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | EvaluationTargetListResponseSchema | None:
    if response.status_code == 200:
        response_200 = EvaluationTargetListResponseSchema.from_dict(response.json())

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
) -> Response[Any | EvaluationTargetListResponseSchema]:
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
    target_type: EvaluationTargetType | None | Unset = UNSET,
    outcome: EvaluationOutcome | None | Unset = UNSET,
    skip: int | Unset = 0,
    limit: int | Unset = 25,
    daterange: None | str | Unset = UNSET,
) -> Response[Any | EvaluationTargetListResponseSchema]:
    """List Agent Evaluation Targets

     List individual evaluation targets for an agent, newest first — the
    drill-down behind a summary count like "302 awaiting evaluation" or a
    metric's pass/fail total.

    Reads live evaluation state directly, not the once-daily rollup used by
    the summary/breakdown endpoints, so a target evaluated moments ago
    already appears here. Filters compose: supplying both `target_type` and
    `outcome` narrows to their intersection. Note that only the run-level
    outcome is stored, so `outcome=failed` cannot be narrowed further to
    "failed because of metric X" — see the detail endpoint for a target's
    raw per-metric values.

    Requires platform administration role (admin or owner).

    Args:
        agent_id (int):
        organisation_id (int | None | Unset): Organisation ID. Defaults to the caller's own
            organisation. Superusers may specify any organisation.
        target_type (EvaluationTargetType | None | Unset): Restrict to one target type (execution,
            message, or conversation).
        outcome (EvaluationOutcome | None | Unset): Restrict to one outcome (passed, failed, or
            not_evaluated).
        skip (int | Unset): Number of items to skip Default: 0.
        limit (int | Unset): Maximum number of items to return Default: 25.
        daterange (None | str | Unset): Date range as 'start,end' (ISO 8601 dates). Either part
            can be omitted, e.g. '2024-01-01,2024-12-31', '2024-01-01,' or ',2024-12-31'. A single
            date without a comma (e.g. '2024-01-01') is also accepted and sets date_from with an open-
            ended date_to.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | EvaluationTargetListResponseSchema]
    """

    kwargs = _get_kwargs(
        agent_id=agent_id,
        organisation_id=organisation_id,
        target_type=target_type,
        outcome=outcome,
        skip=skip,
        limit=limit,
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
    target_type: EvaluationTargetType | None | Unset = UNSET,
    outcome: EvaluationOutcome | None | Unset = UNSET,
    skip: int | Unset = 0,
    limit: int | Unset = 25,
    daterange: None | str | Unset = UNSET,
) -> Any | EvaluationTargetListResponseSchema | None:
    """List Agent Evaluation Targets

     List individual evaluation targets for an agent, newest first — the
    drill-down behind a summary count like "302 awaiting evaluation" or a
    metric's pass/fail total.

    Reads live evaluation state directly, not the once-daily rollup used by
    the summary/breakdown endpoints, so a target evaluated moments ago
    already appears here. Filters compose: supplying both `target_type` and
    `outcome` narrows to their intersection. Note that only the run-level
    outcome is stored, so `outcome=failed` cannot be narrowed further to
    "failed because of metric X" — see the detail endpoint for a target's
    raw per-metric values.

    Requires platform administration role (admin or owner).

    Args:
        agent_id (int):
        organisation_id (int | None | Unset): Organisation ID. Defaults to the caller's own
            organisation. Superusers may specify any organisation.
        target_type (EvaluationTargetType | None | Unset): Restrict to one target type (execution,
            message, or conversation).
        outcome (EvaluationOutcome | None | Unset): Restrict to one outcome (passed, failed, or
            not_evaluated).
        skip (int | Unset): Number of items to skip Default: 0.
        limit (int | Unset): Maximum number of items to return Default: 25.
        daterange (None | str | Unset): Date range as 'start,end' (ISO 8601 dates). Either part
            can be omitted, e.g. '2024-01-01,2024-12-31', '2024-01-01,' or ',2024-12-31'. A single
            date without a comma (e.g. '2024-01-01') is also accepted and sets date_from with an open-
            ended date_to.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | EvaluationTargetListResponseSchema
    """

    return sync_detailed(
        agent_id=agent_id,
        client=client,
        organisation_id=organisation_id,
        target_type=target_type,
        outcome=outcome,
        skip=skip,
        limit=limit,
        daterange=daterange,
    ).parsed


async def asyncio_detailed(
    agent_id: int,
    *,
    client: AuthenticatedClient,
    organisation_id: int | None | Unset = UNSET,
    target_type: EvaluationTargetType | None | Unset = UNSET,
    outcome: EvaluationOutcome | None | Unset = UNSET,
    skip: int | Unset = 0,
    limit: int | Unset = 25,
    daterange: None | str | Unset = UNSET,
) -> Response[Any | EvaluationTargetListResponseSchema]:
    """List Agent Evaluation Targets

     List individual evaluation targets for an agent, newest first — the
    drill-down behind a summary count like "302 awaiting evaluation" or a
    metric's pass/fail total.

    Reads live evaluation state directly, not the once-daily rollup used by
    the summary/breakdown endpoints, so a target evaluated moments ago
    already appears here. Filters compose: supplying both `target_type` and
    `outcome` narrows to their intersection. Note that only the run-level
    outcome is stored, so `outcome=failed` cannot be narrowed further to
    "failed because of metric X" — see the detail endpoint for a target's
    raw per-metric values.

    Requires platform administration role (admin or owner).

    Args:
        agent_id (int):
        organisation_id (int | None | Unset): Organisation ID. Defaults to the caller's own
            organisation. Superusers may specify any organisation.
        target_type (EvaluationTargetType | None | Unset): Restrict to one target type (execution,
            message, or conversation).
        outcome (EvaluationOutcome | None | Unset): Restrict to one outcome (passed, failed, or
            not_evaluated).
        skip (int | Unset): Number of items to skip Default: 0.
        limit (int | Unset): Maximum number of items to return Default: 25.
        daterange (None | str | Unset): Date range as 'start,end' (ISO 8601 dates). Either part
            can be omitted, e.g. '2024-01-01,2024-12-31', '2024-01-01,' or ',2024-12-31'. A single
            date without a comma (e.g. '2024-01-01') is also accepted and sets date_from with an open-
            ended date_to.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | EvaluationTargetListResponseSchema]
    """

    kwargs = _get_kwargs(
        agent_id=agent_id,
        organisation_id=organisation_id,
        target_type=target_type,
        outcome=outcome,
        skip=skip,
        limit=limit,
        daterange=daterange,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    agent_id: int,
    *,
    client: AuthenticatedClient,
    organisation_id: int | None | Unset = UNSET,
    target_type: EvaluationTargetType | None | Unset = UNSET,
    outcome: EvaluationOutcome | None | Unset = UNSET,
    skip: int | Unset = 0,
    limit: int | Unset = 25,
    daterange: None | str | Unset = UNSET,
) -> Any | EvaluationTargetListResponseSchema | None:
    """List Agent Evaluation Targets

     List individual evaluation targets for an agent, newest first — the
    drill-down behind a summary count like "302 awaiting evaluation" or a
    metric's pass/fail total.

    Reads live evaluation state directly, not the once-daily rollup used by
    the summary/breakdown endpoints, so a target evaluated moments ago
    already appears here. Filters compose: supplying both `target_type` and
    `outcome` narrows to their intersection. Note that only the run-level
    outcome is stored, so `outcome=failed` cannot be narrowed further to
    "failed because of metric X" — see the detail endpoint for a target's
    raw per-metric values.

    Requires platform administration role (admin or owner).

    Args:
        agent_id (int):
        organisation_id (int | None | Unset): Organisation ID. Defaults to the caller's own
            organisation. Superusers may specify any organisation.
        target_type (EvaluationTargetType | None | Unset): Restrict to one target type (execution,
            message, or conversation).
        outcome (EvaluationOutcome | None | Unset): Restrict to one outcome (passed, failed, or
            not_evaluated).
        skip (int | Unset): Number of items to skip Default: 0.
        limit (int | Unset): Maximum number of items to return Default: 25.
        daterange (None | str | Unset): Date range as 'start,end' (ISO 8601 dates). Either part
            can be omitted, e.g. '2024-01-01,2024-12-31', '2024-01-01,' or ',2024-12-31'. A single
            date without a comma (e.g. '2024-01-01') is also accepted and sets date_from with an open-
            ended date_to.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | EvaluationTargetListResponseSchema
    """

    return (
        await asyncio_detailed(
            agent_id=agent_id,
            client=client,
            organisation_id=organisation_id,
            target_type=target_type,
            outcome=outcome,
            skip=skip,
            limit=limit,
            daterange=daterange,
        )
    ).parsed
