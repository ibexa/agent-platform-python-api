from http import HTTPStatus
from typing import Any, cast

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.create_trigger_payload_schema import CreateTriggerPayloadSchema
from ...models.trigger_response_schema import TriggerResponseSchema
from ...types import Response


def _get_kwargs(
    *,
    body: CreateTriggerPayloadSchema,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/triggers/",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | TriggerResponseSchema | None:
    if response.status_code == 201:
        response_201 = TriggerResponseSchema.from_dict(response.json())

        return response_201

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
    *,
    client: AuthenticatedClient,
    body: CreateTriggerPayloadSchema,
) -> Response[Any | TriggerResponseSchema]:
    """Create Trigger

     Create a new trigger bound to an agent.

    A plain `def`: a remote trigger registers its webhook with the 3rd-party
    system, blocking I/O that FastAPI then runs in its threadpool. A 3rd party
    that refuses gives 400, one that cannot be reached 502; no trigger is
    created either way.

    The agent must exist within the caller's organisation. Scheduler-type
    triggers are automatically registered with Celery Beat.

    `response_format` sets the shape the runs this trigger starts answer in;
    omit it to use the default for the kind of trigger — `TEXT` for a manual
    "Run now", `JSON` for a schedule, a webhook or a remote source.

    `config` is validated against the definition's `config_schema`, available
    from `GET /triggers/definitions`. Note that a scheduler `day_of_month` is
    NOT checked against the target month: a day the month is too short for
    means "that month's last day", so 31 is how you say "the last day", and
    `month=2, day_of_month=31` is accepted and runs on 28/29 February rather
    than being rejected.

    Args:
        body (CreateTriggerPayloadSchema): Request schema for creating a trigger.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | TriggerResponseSchema]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    body: CreateTriggerPayloadSchema,
) -> Any | TriggerResponseSchema | None:
    """Create Trigger

     Create a new trigger bound to an agent.

    A plain `def`: a remote trigger registers its webhook with the 3rd-party
    system, blocking I/O that FastAPI then runs in its threadpool. A 3rd party
    that refuses gives 400, one that cannot be reached 502; no trigger is
    created either way.

    The agent must exist within the caller's organisation. Scheduler-type
    triggers are automatically registered with Celery Beat.

    `response_format` sets the shape the runs this trigger starts answer in;
    omit it to use the default for the kind of trigger — `TEXT` for a manual
    "Run now", `JSON` for a schedule, a webhook or a remote source.

    `config` is validated against the definition's `config_schema`, available
    from `GET /triggers/definitions`. Note that a scheduler `day_of_month` is
    NOT checked against the target month: a day the month is too short for
    means "that month's last day", so 31 is how you say "the last day", and
    `month=2, day_of_month=31` is accepted and runs on 28/29 February rather
    than being rejected.

    Args:
        body (CreateTriggerPayloadSchema): Request schema for creating a trigger.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | TriggerResponseSchema
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: CreateTriggerPayloadSchema,
) -> Response[Any | TriggerResponseSchema]:
    """Create Trigger

     Create a new trigger bound to an agent.

    A plain `def`: a remote trigger registers its webhook with the 3rd-party
    system, blocking I/O that FastAPI then runs in its threadpool. A 3rd party
    that refuses gives 400, one that cannot be reached 502; no trigger is
    created either way.

    The agent must exist within the caller's organisation. Scheduler-type
    triggers are automatically registered with Celery Beat.

    `response_format` sets the shape the runs this trigger starts answer in;
    omit it to use the default for the kind of trigger — `TEXT` for a manual
    "Run now", `JSON` for a schedule, a webhook or a remote source.

    `config` is validated against the definition's `config_schema`, available
    from `GET /triggers/definitions`. Note that a scheduler `day_of_month` is
    NOT checked against the target month: a day the month is too short for
    means "that month's last day", so 31 is how you say "the last day", and
    `month=2, day_of_month=31` is accepted and runs on 28/29 February rather
    than being rejected.

    Args:
        body (CreateTriggerPayloadSchema): Request schema for creating a trigger.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | TriggerResponseSchema]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: CreateTriggerPayloadSchema,
) -> Any | TriggerResponseSchema | None:
    """Create Trigger

     Create a new trigger bound to an agent.

    A plain `def`: a remote trigger registers its webhook with the 3rd-party
    system, blocking I/O that FastAPI then runs in its threadpool. A 3rd party
    that refuses gives 400, one that cannot be reached 502; no trigger is
    created either way.

    The agent must exist within the caller's organisation. Scheduler-type
    triggers are automatically registered with Celery Beat.

    `response_format` sets the shape the runs this trigger starts answer in;
    omit it to use the default for the kind of trigger — `TEXT` for a manual
    "Run now", `JSON` for a schedule, a webhook or a remote source.

    `config` is validated against the definition's `config_schema`, available
    from `GET /triggers/definitions`. Note that a scheduler `day_of_month` is
    NOT checked against the target month: a day the month is too short for
    means "that month's last day", so 31 is how you say "the last day", and
    `month=2, day_of_month=31` is accepted and runs on 28/29 February rather
    than being rejected.

    Args:
        body (CreateTriggerPayloadSchema): Request schema for creating a trigger.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | TriggerResponseSchema
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
