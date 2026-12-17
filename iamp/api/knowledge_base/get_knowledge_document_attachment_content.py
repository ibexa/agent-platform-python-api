from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...types import UNSET, Response


def _get_kwargs(
    node_id: int,
    attachment_id: UUID,
    *,
    token: str,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["token"] = token

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/knowledge-base/nodes/{node_id}/attachments/{attachment_id}/content".format(
            node_id=quote(str(node_id), safe=""),
            attachment_id=quote(str(attachment_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | None:
    if response.status_code == 200:
        return None

    if response.status_code == 304:
        return None

    if response.status_code == 401:
        return None

    if response.status_code == 404:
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
    node_id: int,
    attachment_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    token: str,
) -> Response[Any]:
    """Get knowledge node attachment content

     Serve an attachment's bytes, authorised by the signed token in its `url`.

    No bearer token is needed, so the URL works as an `<img>` source. Images
    are served inline; every other type is served as a download, so a browser
    never renders an uploaded HTML or text file as a page. Attachments never
    change, so the response carries an ETag and a matching `If-None-Match`
    gets 304. 401 if the token is invalid or expired (fetch the document or
    skill again for a fresh URL); 404 if the token names a different
    attachment, or the attachment or its document or skill no longer exists.

    Args:
        node_id (int):
        attachment_id (UUID):
        token (str): Signed token from the attachment's `url`. It names the attachment, document
            and organisation, and expires.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
    """

    kwargs = _get_kwargs(
        node_id=node_id,
        attachment_id=attachment_id,
        token=token,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


async def asyncio_detailed(
    node_id: int,
    attachment_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    token: str,
) -> Response[Any]:
    """Get knowledge node attachment content

     Serve an attachment's bytes, authorised by the signed token in its `url`.

    No bearer token is needed, so the URL works as an `<img>` source. Images
    are served inline; every other type is served as a download, so a browser
    never renders an uploaded HTML or text file as a page. Attachments never
    change, so the response carries an ETag and a matching `If-None-Match`
    gets 304. 401 if the token is invalid or expired (fetch the document or
    skill again for a fresh URL); 404 if the token names a different
    attachment, or the attachment or its document or skill no longer exists.

    Args:
        node_id (int):
        attachment_id (UUID):
        token (str): Signed token from the attachment's `url`. It names the attachment, document
            and organisation, and expires.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
    """

    kwargs = _get_kwargs(
        node_id=node_id,
        attachment_id=attachment_id,
        token=token,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)
