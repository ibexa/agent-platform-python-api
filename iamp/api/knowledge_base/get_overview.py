from http import HTTPStatus
from typing import Any, cast

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.knowledge_base_overview_response_schema import (
    KnowledgeBaseOverviewResponseSchema,
)
from ...models.usage_grouping import UsageGrouping
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    group: None | Unset | UsageGrouping = UNSET,
    daterange: None | str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_group: None | str | Unset
    if isinstance(group, Unset):
        json_group = UNSET
    elif isinstance(group, UsageGrouping):
        json_group = group.value
    else:
        json_group = group
    params["group"] = json_group

    json_daterange: None | str | Unset
    if isinstance(daterange, Unset):
        json_daterange = UNSET
    else:
        json_daterange = daterange
    params["daterange"] = json_daterange

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/knowledge-base/overview",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | KnowledgeBaseOverviewResponseSchema | None:
    if response.status_code == 200:
        response_200 = KnowledgeBaseOverviewResponseSchema.from_dict(response.json())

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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Any | KnowledgeBaseOverviewResponseSchema]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    group: None | Unset | UsageGrouping = UNSET,
    daterange: None | str | Unset = UNSET,
) -> Response[Any | KnowledgeBaseOverviewResponseSchema]:
    """Get knowledge base overview

     Get the Knowledge Base "overview" tab.

    Reports six organisation-wide signals — total documents, content
    citations, total drafts, drafts older than 60 days, failed documents
    (parse or embedding failure), and documents with a duplicate
    (case-insensitive) name. Each metric carries its current total, the
    change against the count before the current calendar month, and (except
    `stale_drafts`, a snapshot with no time axis) a `group`-bucketed time
    series of new occurrences across `date_range`. Accessible by any member
    of the organisation.

    Args:
        group (None | Unset | UsageGrouping): Time grouping granularity for each metric's series.
            If omitted, all activity in the range is aggregated into a single total.
        daterange (None | str | Unset): Date range as 'start,end' (ISO 8601 dates). Either part
            can be omitted, e.g. '2024-01-01,2024-12-31', '2024-01-01,' or ',2024-12-31'. A single
            date without a comma (e.g. '2024-01-01') is also accepted and sets date_from with an open-
            ended date_to.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | KnowledgeBaseOverviewResponseSchema]
    """

    kwargs = _get_kwargs(
        group=group,
        daterange=daterange,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    group: None | Unset | UsageGrouping = UNSET,
    daterange: None | str | Unset = UNSET,
) -> Any | KnowledgeBaseOverviewResponseSchema | None:
    """Get knowledge base overview

     Get the Knowledge Base "overview" tab.

    Reports six organisation-wide signals — total documents, content
    citations, total drafts, drafts older than 60 days, failed documents
    (parse or embedding failure), and documents with a duplicate
    (case-insensitive) name. Each metric carries its current total, the
    change against the count before the current calendar month, and (except
    `stale_drafts`, a snapshot with no time axis) a `group`-bucketed time
    series of new occurrences across `date_range`. Accessible by any member
    of the organisation.

    Args:
        group (None | Unset | UsageGrouping): Time grouping granularity for each metric's series.
            If omitted, all activity in the range is aggregated into a single total.
        daterange (None | str | Unset): Date range as 'start,end' (ISO 8601 dates). Either part
            can be omitted, e.g. '2024-01-01,2024-12-31', '2024-01-01,' or ',2024-12-31'. A single
            date without a comma (e.g. '2024-01-01') is also accepted and sets date_from with an open-
            ended date_to.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | KnowledgeBaseOverviewResponseSchema
    """

    return sync_detailed(
        client=client,
        group=group,
        daterange=daterange,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    group: None | Unset | UsageGrouping = UNSET,
    daterange: None | str | Unset = UNSET,
) -> Response[Any | KnowledgeBaseOverviewResponseSchema]:
    """Get knowledge base overview

     Get the Knowledge Base "overview" tab.

    Reports six organisation-wide signals — total documents, content
    citations, total drafts, drafts older than 60 days, failed documents
    (parse or embedding failure), and documents with a duplicate
    (case-insensitive) name. Each metric carries its current total, the
    change against the count before the current calendar month, and (except
    `stale_drafts`, a snapshot with no time axis) a `group`-bucketed time
    series of new occurrences across `date_range`. Accessible by any member
    of the organisation.

    Args:
        group (None | Unset | UsageGrouping): Time grouping granularity for each metric's series.
            If omitted, all activity in the range is aggregated into a single total.
        daterange (None | str | Unset): Date range as 'start,end' (ISO 8601 dates). Either part
            can be omitted, e.g. '2024-01-01,2024-12-31', '2024-01-01,' or ',2024-12-31'. A single
            date without a comma (e.g. '2024-01-01') is also accepted and sets date_from with an open-
            ended date_to.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | KnowledgeBaseOverviewResponseSchema]
    """

    kwargs = _get_kwargs(
        group=group,
        daterange=daterange,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    group: None | Unset | UsageGrouping = UNSET,
    daterange: None | str | Unset = UNSET,
) -> Any | KnowledgeBaseOverviewResponseSchema | None:
    """Get knowledge base overview

     Get the Knowledge Base "overview" tab.

    Reports six organisation-wide signals — total documents, content
    citations, total drafts, drafts older than 60 days, failed documents
    (parse or embedding failure), and documents with a duplicate
    (case-insensitive) name. Each metric carries its current total, the
    change against the count before the current calendar month, and (except
    `stale_drafts`, a snapshot with no time axis) a `group`-bucketed time
    series of new occurrences across `date_range`. Accessible by any member
    of the organisation.

    Args:
        group (None | Unset | UsageGrouping): Time grouping granularity for each metric's series.
            If omitted, all activity in the range is aggregated into a single total.
        daterange (None | str | Unset): Date range as 'start,end' (ISO 8601 dates). Either part
            can be omitted, e.g. '2024-01-01,2024-12-31', '2024-01-01,' or ',2024-12-31'. A single
            date without a comma (e.g. '2024-01-01') is also accepted and sets date_from with an open-
            ended date_to.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | KnowledgeBaseOverviewResponseSchema
    """

    return (
        await asyncio_detailed(
            client=client,
            group=group,
            daterange=daterange,
        )
    ).parsed
