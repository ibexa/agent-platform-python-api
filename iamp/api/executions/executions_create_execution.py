from http import HTTPStatus
from typing import Any, cast

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.create_execution_payload_schema import CreateExecutionPayloadSchema
from ...models.create_execution_response_schema import CreateExecutionResponseSchema
from ...types import Response


def _get_kwargs(
    *,
    body: CreateExecutionPayloadSchema,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/executions/",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | CreateExecutionResponseSchema | None:
    if response.status_code == 201:
        response_201 = CreateExecutionResponseSchema.from_dict(response.json())

        return response_201

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 401:
        response_401 = cast(Any, None)
        return response_401

    if response.status_code == 402:
        response_402 = cast(Any, None)
        return response_402

    if response.status_code == 403:
        response_403 = cast(Any, None)
        return response_403

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Any | CreateExecutionResponseSchema]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: CreateExecutionPayloadSchema,
) -> Response[Any | CreateExecutionResponseSchema]:
    """Create Execution

     Run agent.

    Users can only trigger agents within their organisation, and only while that
    organisation still has credits: a non-positive balance is refused with 402 and
    no execution is created.

    The shape of the result is decided here and recorded on the execution, so it
    cannot change while the run is in flight. `response_format` in the body wins;
    without it the agent's "Run now" trigger decides; without that a manual run
    answers in `TEXT`, since it is read by whoever started it. `JSON` is enforced
    against the agent's own output schema where it declares one, and otherwise
    against an object carrying the answer under `result`.

    Args:
        body (CreateExecutionPayloadSchema): Pydantic schema for agent run request.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | CreateExecutionResponseSchema]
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
    body: CreateExecutionPayloadSchema,
) -> Any | CreateExecutionResponseSchema | None:
    """Create Execution

     Run agent.

    Users can only trigger agents within their organisation, and only while that
    organisation still has credits: a non-positive balance is refused with 402 and
    no execution is created.

    The shape of the result is decided here and recorded on the execution, so it
    cannot change while the run is in flight. `response_format` in the body wins;
    without it the agent's "Run now" trigger decides; without that a manual run
    answers in `TEXT`, since it is read by whoever started it. `JSON` is enforced
    against the agent's own output schema where it declares one, and otherwise
    against an object carrying the answer under `result`.

    Args:
        body (CreateExecutionPayloadSchema): Pydantic schema for agent run request.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | CreateExecutionResponseSchema
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: CreateExecutionPayloadSchema,
) -> Response[Any | CreateExecutionResponseSchema]:
    """Create Execution

     Run agent.

    Users can only trigger agents within their organisation, and only while that
    organisation still has credits: a non-positive balance is refused with 402 and
    no execution is created.

    The shape of the result is decided here and recorded on the execution, so it
    cannot change while the run is in flight. `response_format` in the body wins;
    without it the agent's "Run now" trigger decides; without that a manual run
    answers in `TEXT`, since it is read by whoever started it. `JSON` is enforced
    against the agent's own output schema where it declares one, and otherwise
    against an object carrying the answer under `result`.

    Args:
        body (CreateExecutionPayloadSchema): Pydantic schema for agent run request.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | CreateExecutionResponseSchema]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: CreateExecutionPayloadSchema,
) -> Any | CreateExecutionResponseSchema | None:
    """Create Execution

     Run agent.

    Users can only trigger agents within their organisation, and only while that
    organisation still has credits: a non-positive balance is refused with 402 and
    no execution is created.

    The shape of the result is decided here and recorded on the execution, so it
    cannot change while the run is in flight. `response_format` in the body wins;
    without it the agent's "Run now" trigger decides; without that a manual run
    answers in `TEXT`, since it is read by whoever started it. `JSON` is enforced
    against the agent's own output schema where it declares one, and otherwise
    against an object carrying the answer under `result`.

    Args:
        body (CreateExecutionPayloadSchema): Pydantic schema for agent run request.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | CreateExecutionResponseSchema
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
