from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.trigger_response_schema import TriggerResponseSchema
from ...models.update_trigger_payload_schema import UpdateTriggerPayloadSchema
from ...types import Response


def _get_kwargs(
    trigger_id: UUID,
    *,
    body: UpdateTriggerPayloadSchema,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/api/v1/triggers/{trigger_id}".format(
            trigger_id=quote(str(trigger_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | TriggerResponseSchema | None:
    if response.status_code == 200:
        response_200 = TriggerResponseSchema.from_dict(response.json())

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

    if response.status_code == 502:
        response_502 = cast(Any, None)
        return response_502

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Any | TriggerResponseSchema]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    trigger_id: UUID,
    *,
    client: AuthenticatedClient,
    body: UpdateTriggerPayloadSchema,
) -> Response[Any | TriggerResponseSchema]:
    """Update Trigger

     Partially update a trigger's mutable fields (`config`, `agent_args`,
    `response_format`).

    `config` is merged over the stored config at the top level: keys present
    in the body are updated, omitted keys keep their stored value. `agent_args`
    is likewise preserved when omitted — sending it (even as `null`) replaces
    the value, omitting it keeps the existing one. `response_format` follows the
    same rule: omitting it keeps the stored format, sending `null` clears it so
    runs fall back to the default for this kind of trigger.

    The merged result is validated as a whole against the definition's
    `config_schema`, so a partial edit can still be rejected over a field it
    didn't touch. Scheduler `day_of_month` values follow the same rule as on
    create: a day the target month is too short for runs on that month's last
    day rather than being rejected.

    Args:
        trigger_id (UUID):
        body (UpdateTriggerPayloadSchema): Request body for updating a trigger.

            `config` is merged into the stored config at the top level: keys present
            in the body overwrite stored values, omitted keys are preserved. This
            makes partial edits possible — in particular sensitive webhook keys
            (`token`, `secret`), which are stripped on read and so can never be
            echoed back by a client. Send an explicit `null` to clear a field. The
            merge happens in `_validate_update_trigger_payload`.
            `agent_args` is optional and behaves like `config`: omit it to keep the
            existing value, or send it (a value, or `null` for "no extra args") to
            replace it. The route distinguishes omitted from explicit via
            `model_fields_set`; the service preserves the existing beat kwargs when
            it's omitted (they aren't persisted on the row).
            `response_format` behaves the same way: omit it to keep the stored format,
            or send it to replace it — including an explicit `null`, which clears the
            override and hands the decision back to the kind of trigger.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | TriggerResponseSchema]
    """

    kwargs = _get_kwargs(
        trigger_id=trigger_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    trigger_id: UUID,
    *,
    client: AuthenticatedClient,
    body: UpdateTriggerPayloadSchema,
) -> Any | TriggerResponseSchema | None:
    """Update Trigger

     Partially update a trigger's mutable fields (`config`, `agent_args`,
    `response_format`).

    `config` is merged over the stored config at the top level: keys present
    in the body are updated, omitted keys keep their stored value. `agent_args`
    is likewise preserved when omitted — sending it (even as `null`) replaces
    the value, omitting it keeps the existing one. `response_format` follows the
    same rule: omitting it keeps the stored format, sending `null` clears it so
    runs fall back to the default for this kind of trigger.

    The merged result is validated as a whole against the definition's
    `config_schema`, so a partial edit can still be rejected over a field it
    didn't touch. Scheduler `day_of_month` values follow the same rule as on
    create: a day the target month is too short for runs on that month's last
    day rather than being rejected.

    Args:
        trigger_id (UUID):
        body (UpdateTriggerPayloadSchema): Request body for updating a trigger.

            `config` is merged into the stored config at the top level: keys present
            in the body overwrite stored values, omitted keys are preserved. This
            makes partial edits possible — in particular sensitive webhook keys
            (`token`, `secret`), which are stripped on read and so can never be
            echoed back by a client. Send an explicit `null` to clear a field. The
            merge happens in `_validate_update_trigger_payload`.
            `agent_args` is optional and behaves like `config`: omit it to keep the
            existing value, or send it (a value, or `null` for "no extra args") to
            replace it. The route distinguishes omitted from explicit via
            `model_fields_set`; the service preserves the existing beat kwargs when
            it's omitted (they aren't persisted on the row).
            `response_format` behaves the same way: omit it to keep the stored format,
            or send it to replace it — including an explicit `null`, which clears the
            override and hands the decision back to the kind of trigger.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | TriggerResponseSchema
    """

    return sync_detailed(
        trigger_id=trigger_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    trigger_id: UUID,
    *,
    client: AuthenticatedClient,
    body: UpdateTriggerPayloadSchema,
) -> Response[Any | TriggerResponseSchema]:
    """Update Trigger

     Partially update a trigger's mutable fields (`config`, `agent_args`,
    `response_format`).

    `config` is merged over the stored config at the top level: keys present
    in the body are updated, omitted keys keep their stored value. `agent_args`
    is likewise preserved when omitted — sending it (even as `null`) replaces
    the value, omitting it keeps the existing one. `response_format` follows the
    same rule: omitting it keeps the stored format, sending `null` clears it so
    runs fall back to the default for this kind of trigger.

    The merged result is validated as a whole against the definition's
    `config_schema`, so a partial edit can still be rejected over a field it
    didn't touch. Scheduler `day_of_month` values follow the same rule as on
    create: a day the target month is too short for runs on that month's last
    day rather than being rejected.

    Args:
        trigger_id (UUID):
        body (UpdateTriggerPayloadSchema): Request body for updating a trigger.

            `config` is merged into the stored config at the top level: keys present
            in the body overwrite stored values, omitted keys are preserved. This
            makes partial edits possible — in particular sensitive webhook keys
            (`token`, `secret`), which are stripped on read and so can never be
            echoed back by a client. Send an explicit `null` to clear a field. The
            merge happens in `_validate_update_trigger_payload`.
            `agent_args` is optional and behaves like `config`: omit it to keep the
            existing value, or send it (a value, or `null` for "no extra args") to
            replace it. The route distinguishes omitted from explicit via
            `model_fields_set`; the service preserves the existing beat kwargs when
            it's omitted (they aren't persisted on the row).
            `response_format` behaves the same way: omit it to keep the stored format,
            or send it to replace it — including an explicit `null`, which clears the
            override and hands the decision back to the kind of trigger.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | TriggerResponseSchema]
    """

    kwargs = _get_kwargs(
        trigger_id=trigger_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    trigger_id: UUID,
    *,
    client: AuthenticatedClient,
    body: UpdateTriggerPayloadSchema,
) -> Any | TriggerResponseSchema | None:
    """Update Trigger

     Partially update a trigger's mutable fields (`config`, `agent_args`,
    `response_format`).

    `config` is merged over the stored config at the top level: keys present
    in the body are updated, omitted keys keep their stored value. `agent_args`
    is likewise preserved when omitted — sending it (even as `null`) replaces
    the value, omitting it keeps the existing one. `response_format` follows the
    same rule: omitting it keeps the stored format, sending `null` clears it so
    runs fall back to the default for this kind of trigger.

    The merged result is validated as a whole against the definition's
    `config_schema`, so a partial edit can still be rejected over a field it
    didn't touch. Scheduler `day_of_month` values follow the same rule as on
    create: a day the target month is too short for runs on that month's last
    day rather than being rejected.

    Args:
        trigger_id (UUID):
        body (UpdateTriggerPayloadSchema): Request body for updating a trigger.

            `config` is merged into the stored config at the top level: keys present
            in the body overwrite stored values, omitted keys are preserved. This
            makes partial edits possible — in particular sensitive webhook keys
            (`token`, `secret`), which are stripped on read and so can never be
            echoed back by a client. Send an explicit `null` to clear a field. The
            merge happens in `_validate_update_trigger_payload`.
            `agent_args` is optional and behaves like `config`: omit it to keep the
            existing value, or send it (a value, or `null` for "no extra args") to
            replace it. The route distinguishes omitted from explicit via
            `model_fields_set`; the service preserves the existing beat kwargs when
            it's omitted (they aren't persisted on the row).
            `response_format` behaves the same way: omit it to keep the stored format,
            or send it to replace it — including an explicit `null`, which clears the
            override and hands the decision back to the kind of trigger.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | TriggerResponseSchema
    """

    return (
        await asyncio_detailed(
            trigger_id=trigger_id,
            client=client,
            body=body,
        )
    ).parsed
