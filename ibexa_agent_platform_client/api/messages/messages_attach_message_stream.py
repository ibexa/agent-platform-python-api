from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...types import UNSET, Response, Unset


def _get_kwargs(
    conversation_id: int,
    *,
    last_event_id: None | str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(last_event_id, Unset):
        headers["Last-Event-ID"] = last_event_id

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/conversations/{conversation_id}/messages/stream".format(
            conversation_id=quote(str(conversation_id), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | None:
    if response.status_code == 200:
        return None

    if response.status_code == 401:
        return None

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Any]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    conversation_id: int,
    *,
    client: AuthenticatedClient,
    last_event_id: None | str | Unset = UNSET,
) -> Response[Any]:
    """Attach Message Stream

     Read the conversation's in-flight agent response.

    The safe counterpart to ``POST`` on this path: that one starts a run, this one
    only watches whichever run is current. So it never consumes credits, cannot be
    refused with ``locked``, needs only read access, and any number of clients may
    call it at once — a second browser tab, or the same client resuming after a
    dropped connection.

    Send ``Last-Event-ID`` to resume. The id names both the run and the position
    within it, so a resume carries on with the run it was watching — through to
    its ``done``, even if that run has finished in the meantime and the
    conversation has moved on. That is what lets a client keep *appending* streamed
    frames after a dropped connection rather than replacing the turn wholesale. An
    id this API did not issue is ignored, and the live run served instead.

    Omit it — a second tab, a fresh page — and the response follows whichever run
    is live, from its first frame.

    A run's terminal frame carries an *empty* ``id``, which resets the cursor. So a
    client that reconnects after one is served the live run rather than the finished
    one it was watching: the conversation is shared, and the turn that comes next
    may be somebody else's. That is what stops an auto-reconnecting client from
    pinning itself to a dead run.

    Always ``200``. When there is nothing to serve — no run live and no resumable
    cursor, or a cursor whose run has expired — the single frame
    ``event: no_active_run`` is returned and the response ends, so a client needs
    no status-code handling to tell that apart from any other outcome. Fall back to
    ``GET .../messages/`` there: a run's message is persisted before its ``done``
    frame, so by then the result is already readable.

    When the server has no stream capacity left, the stream ends with an
    ``error`` frame with code ``streaming_busy`` and no ``id``, so the cursor is
    kept: reconnect to resume.

    Args:
        conversation_id (int):
        last_event_id (None | str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
    """

    kwargs = _get_kwargs(
        conversation_id=conversation_id,
        last_event_id=last_event_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


async def asyncio_detailed(
    conversation_id: int,
    *,
    client: AuthenticatedClient,
    last_event_id: None | str | Unset = UNSET,
) -> Response[Any]:
    """Attach Message Stream

     Read the conversation's in-flight agent response.

    The safe counterpart to ``POST`` on this path: that one starts a run, this one
    only watches whichever run is current. So it never consumes credits, cannot be
    refused with ``locked``, needs only read access, and any number of clients may
    call it at once — a second browser tab, or the same client resuming after a
    dropped connection.

    Send ``Last-Event-ID`` to resume. The id names both the run and the position
    within it, so a resume carries on with the run it was watching — through to
    its ``done``, even if that run has finished in the meantime and the
    conversation has moved on. That is what lets a client keep *appending* streamed
    frames after a dropped connection rather than replacing the turn wholesale. An
    id this API did not issue is ignored, and the live run served instead.

    Omit it — a second tab, a fresh page — and the response follows whichever run
    is live, from its first frame.

    A run's terminal frame carries an *empty* ``id``, which resets the cursor. So a
    client that reconnects after one is served the live run rather than the finished
    one it was watching: the conversation is shared, and the turn that comes next
    may be somebody else's. That is what stops an auto-reconnecting client from
    pinning itself to a dead run.

    Always ``200``. When there is nothing to serve — no run live and no resumable
    cursor, or a cursor whose run has expired — the single frame
    ``event: no_active_run`` is returned and the response ends, so a client needs
    no status-code handling to tell that apart from any other outcome. Fall back to
    ``GET .../messages/`` there: a run's message is persisted before its ``done``
    frame, so by then the result is already readable.

    When the server has no stream capacity left, the stream ends with an
    ``error`` frame with code ``streaming_busy`` and no ``id``, so the cursor is
    kept: reconnect to resume.

    Args:
        conversation_id (int):
        last_event_id (None | str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
    """

    kwargs = _get_kwargs(
        conversation_id=conversation_id,
        last_event_id=last_event_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)
