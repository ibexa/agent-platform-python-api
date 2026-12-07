from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.executions_comparison_response_schema import (
    ExecutionsComparisonResponseSchema,
)
from ...models.spend_comparison_basis import SpendComparisonBasis
from ...types import UNSET, Response, Unset


def _get_kwargs(
    agent_id: int,
    *,
    compare_to: SpendComparisonBasis | Unset = UNSET,
    daterange: str,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_compare_to: str | Unset = UNSET
    if not isinstance(compare_to, Unset):
        json_compare_to = compare_to.value

    params["compare_to"] = json_compare_to

    params["daterange"] = daterange

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/agents/{agent_id}/executions/comparison".format(
            agent_id=quote(str(agent_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | ExecutionsComparisonResponseSchema | None:
    if response.status_code == 200:
        response_200 = ExecutionsComparisonResponseSchema.from_dict(response.json())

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
) -> Response[Any | ExecutionsComparisonResponseSchema]:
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
    compare_to: SpendComparisonBasis | Unset = UNSET,
    daterange: str,
) -> Response[Any | ExecutionsComparisonResponseSchema]:
    """Get Agent Executions Comparison

     Get the "Execution status comparison" card for an agent's Executions tab.

    Compares total executions, success rate and average execution time for the
    requested `daterange` against an earlier window, derived by the server via
    `compare_to`: `PREVIOUS_MONTH` (the default) is the whole calendar month
    before the month the range starts in; `PRECEDING_PERIOD` is the equally
    long window ending the day before the range starts. Also returns the
    current window's average credits consumed per execution.

    Both ends of `daterange` are required, and the end may not precede the
    start. Accessible by any member of the agent's organisation.

    Args:
        agent_id (int):
        compare_to (SpendComparisonBasis | Unset): What a spend comparison's previous window is.

            An explicit choice rather than a rule inferred from the shape of the requested
            range: "the range starts on the 1st, so they must mean the previous month"
            would silently change basis when a caller shifted a rolling window by a day.

            The window arithmetic lives on the enum so the two rules are stated in one
            place, next to each other, where they can be compared.
        daterange (str): Date range as 'start,end' (ISO 8601 dates). Both ends are required for
            this endpoint, e.g. '2026-08-01,2026-08-31'; an open-ended range is rejected with 400.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ExecutionsComparisonResponseSchema]
    """

    kwargs = _get_kwargs(
        agent_id=agent_id,
        compare_to=compare_to,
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
    compare_to: SpendComparisonBasis | Unset = UNSET,
    daterange: str,
) -> Any | ExecutionsComparisonResponseSchema | None:
    """Get Agent Executions Comparison

     Get the "Execution status comparison" card for an agent's Executions tab.

    Compares total executions, success rate and average execution time for the
    requested `daterange` against an earlier window, derived by the server via
    `compare_to`: `PREVIOUS_MONTH` (the default) is the whole calendar month
    before the month the range starts in; `PRECEDING_PERIOD` is the equally
    long window ending the day before the range starts. Also returns the
    current window's average credits consumed per execution.

    Both ends of `daterange` are required, and the end may not precede the
    start. Accessible by any member of the agent's organisation.

    Args:
        agent_id (int):
        compare_to (SpendComparisonBasis | Unset): What a spend comparison's previous window is.

            An explicit choice rather than a rule inferred from the shape of the requested
            range: "the range starts on the 1st, so they must mean the previous month"
            would silently change basis when a caller shifted a rolling window by a day.

            The window arithmetic lives on the enum so the two rules are stated in one
            place, next to each other, where they can be compared.
        daterange (str): Date range as 'start,end' (ISO 8601 dates). Both ends are required for
            this endpoint, e.g. '2026-08-01,2026-08-31'; an open-ended range is rejected with 400.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ExecutionsComparisonResponseSchema
    """

    return sync_detailed(
        agent_id=agent_id,
        client=client,
        compare_to=compare_to,
        daterange=daterange,
    ).parsed


async def asyncio_detailed(
    agent_id: int,
    *,
    client: AuthenticatedClient,
    compare_to: SpendComparisonBasis | Unset = UNSET,
    daterange: str,
) -> Response[Any | ExecutionsComparisonResponseSchema]:
    """Get Agent Executions Comparison

     Get the "Execution status comparison" card for an agent's Executions tab.

    Compares total executions, success rate and average execution time for the
    requested `daterange` against an earlier window, derived by the server via
    `compare_to`: `PREVIOUS_MONTH` (the default) is the whole calendar month
    before the month the range starts in; `PRECEDING_PERIOD` is the equally
    long window ending the day before the range starts. Also returns the
    current window's average credits consumed per execution.

    Both ends of `daterange` are required, and the end may not precede the
    start. Accessible by any member of the agent's organisation.

    Args:
        agent_id (int):
        compare_to (SpendComparisonBasis | Unset): What a spend comparison's previous window is.

            An explicit choice rather than a rule inferred from the shape of the requested
            range: "the range starts on the 1st, so they must mean the previous month"
            would silently change basis when a caller shifted a rolling window by a day.

            The window arithmetic lives on the enum so the two rules are stated in one
            place, next to each other, where they can be compared.
        daterange (str): Date range as 'start,end' (ISO 8601 dates). Both ends are required for
            this endpoint, e.g. '2026-08-01,2026-08-31'; an open-ended range is rejected with 400.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ExecutionsComparisonResponseSchema]
    """

    kwargs = _get_kwargs(
        agent_id=agent_id,
        compare_to=compare_to,
        daterange=daterange,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    agent_id: int,
    *,
    client: AuthenticatedClient,
    compare_to: SpendComparisonBasis | Unset = UNSET,
    daterange: str,
) -> Any | ExecutionsComparisonResponseSchema | None:
    """Get Agent Executions Comparison

     Get the "Execution status comparison" card for an agent's Executions tab.

    Compares total executions, success rate and average execution time for the
    requested `daterange` against an earlier window, derived by the server via
    `compare_to`: `PREVIOUS_MONTH` (the default) is the whole calendar month
    before the month the range starts in; `PRECEDING_PERIOD` is the equally
    long window ending the day before the range starts. Also returns the
    current window's average credits consumed per execution.

    Both ends of `daterange` are required, and the end may not precede the
    start. Accessible by any member of the agent's organisation.

    Args:
        agent_id (int):
        compare_to (SpendComparisonBasis | Unset): What a spend comparison's previous window is.

            An explicit choice rather than a rule inferred from the shape of the requested
            range: "the range starts on the 1st, so they must mean the previous month"
            would silently change basis when a caller shifted a rolling window by a day.

            The window arithmetic lives on the enum so the two rules are stated in one
            place, next to each other, where they can be compared.
        daterange (str): Date range as 'start,end' (ISO 8601 dates). Both ends are required for
            this endpoint, e.g. '2026-08-01,2026-08-31'; an open-ended range is rejected with 400.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ExecutionsComparisonResponseSchema
    """

    return (
        await asyncio_detailed(
            agent_id=agent_id,
            client=client,
            compare_to=compare_to,
            daterange=daterange,
        )
    ).parsed
