from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.report_response_schema import ReportResponseSchema
from ...models.update_action_item_payload_schema import UpdateActionItemPayloadSchema
from ...types import Response


def _get_kwargs(
    report_id: int,
    block_id: str,
    line_id: int,
    *,
    body: UpdateActionItemPayloadSchema,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/api/v1/reports/{report_id}/blocks/{block_id}/action-items/{line_id}".format(
            report_id=quote(str(report_id), safe=""),
            block_id=quote(str(block_id), safe=""),
            line_id=quote(str(line_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | ReportResponseSchema | None:
    if response.status_code == 200:
        response_200 = ReportResponseSchema.from_dict(response.json())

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
) -> Response[Any | ReportResponseSchema]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    report_id: int,
    block_id: str,
    line_id: int,
    *,
    client: AuthenticatedClient,
    body: UpdateActionItemPayloadSchema,
) -> Response[Any | ReportResponseSchema]:
    """Update report action item

     Patch one action item's status, assignee, and/or due date.

    `line_id` is the 0-based position of the action item within the
    `action_items` block's `actions` list. Merge semantics: only fields
    present in the body are changed; send `null` to explicitly clear
    `assignee` or `due_date`, and omit a field to leave it as-is.

    Args:
        report_id (int):
        block_id (str):
        line_id (int):
        body (UpdateActionItemPayloadSchema): Request schema for patching one action item within
            an action_items block.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ReportResponseSchema]
    """

    kwargs = _get_kwargs(
        report_id=report_id,
        block_id=block_id,
        line_id=line_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    report_id: int,
    block_id: str,
    line_id: int,
    *,
    client: AuthenticatedClient,
    body: UpdateActionItemPayloadSchema,
) -> Any | ReportResponseSchema | None:
    """Update report action item

     Patch one action item's status, assignee, and/or due date.

    `line_id` is the 0-based position of the action item within the
    `action_items` block's `actions` list. Merge semantics: only fields
    present in the body are changed; send `null` to explicitly clear
    `assignee` or `due_date`, and omit a field to leave it as-is.

    Args:
        report_id (int):
        block_id (str):
        line_id (int):
        body (UpdateActionItemPayloadSchema): Request schema for patching one action item within
            an action_items block.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ReportResponseSchema
    """

    return sync_detailed(
        report_id=report_id,
        block_id=block_id,
        line_id=line_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    report_id: int,
    block_id: str,
    line_id: int,
    *,
    client: AuthenticatedClient,
    body: UpdateActionItemPayloadSchema,
) -> Response[Any | ReportResponseSchema]:
    """Update report action item

     Patch one action item's status, assignee, and/or due date.

    `line_id` is the 0-based position of the action item within the
    `action_items` block's `actions` list. Merge semantics: only fields
    present in the body are changed; send `null` to explicitly clear
    `assignee` or `due_date`, and omit a field to leave it as-is.

    Args:
        report_id (int):
        block_id (str):
        line_id (int):
        body (UpdateActionItemPayloadSchema): Request schema for patching one action item within
            an action_items block.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ReportResponseSchema]
    """

    kwargs = _get_kwargs(
        report_id=report_id,
        block_id=block_id,
        line_id=line_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    report_id: int,
    block_id: str,
    line_id: int,
    *,
    client: AuthenticatedClient,
    body: UpdateActionItemPayloadSchema,
) -> Any | ReportResponseSchema | None:
    """Update report action item

     Patch one action item's status, assignee, and/or due date.

    `line_id` is the 0-based position of the action item within the
    `action_items` block's `actions` list. Merge semantics: only fields
    present in the body are changed; send `null` to explicitly clear
    `assignee` or `due_date`, and omit a field to leave it as-is.

    Args:
        report_id (int):
        block_id (str):
        line_id (int):
        body (UpdateActionItemPayloadSchema): Request schema for patching one action item within
            an action_items block.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ReportResponseSchema
    """

    return (
        await asyncio_detailed(
            report_id=report_id,
            block_id=block_id,
            line_id=line_id,
            client=client,
            body=body,
        )
    ).parsed
