from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.integrations_messaging_message import IntegrationsMessagingMessage
from ...models.post_api_20270101_resources_integrations_messaging_messages_record_status_body import (
    PostApi20270101ResourcesIntegrationsMessagingMessagesRecordStatusBody,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: PostApi20270101ResourcesIntegrationsMessagingMessagesRecordStatusBody | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/2027-01-01/resources/integrations_messaging/messages/record_status",
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> IntegrationsMessagingMessage | None:
    if response.status_code == 200:
        response_200 = IntegrationsMessagingMessage.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[IntegrationsMessagingMessage]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: PostApi20270101ResourcesIntegrationsMessagingMessagesRecordStatusBody | Unset = UNSET,
) -> Response[IntegrationsMessagingMessage]:
    """Record the delivery status of a Message

     Records the delivery status the channel reported for a message the company sent through this app.

    Args:
        body (PostApi20270101ResourcesIntegrationsMessagingMessagesRecordStatusBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[IntegrationsMessagingMessage]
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
    body: PostApi20270101ResourcesIntegrationsMessagingMessagesRecordStatusBody | Unset = UNSET,
) -> IntegrationsMessagingMessage | None:
    """Record the delivery status of a Message

     Records the delivery status the channel reported for a message the company sent through this app.

    Args:
        body (PostApi20270101ResourcesIntegrationsMessagingMessagesRecordStatusBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        IntegrationsMessagingMessage
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: PostApi20270101ResourcesIntegrationsMessagingMessagesRecordStatusBody | Unset = UNSET,
) -> Response[IntegrationsMessagingMessage]:
    """Record the delivery status of a Message

     Records the delivery status the channel reported for a message the company sent through this app.

    Args:
        body (PostApi20270101ResourcesIntegrationsMessagingMessagesRecordStatusBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[IntegrationsMessagingMessage]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: PostApi20270101ResourcesIntegrationsMessagingMessagesRecordStatusBody | Unset = UNSET,
) -> IntegrationsMessagingMessage | None:
    """Record the delivery status of a Message

     Records the delivery status the channel reported for a message the company sent through this app.

    Args:
        body (PostApi20270101ResourcesIntegrationsMessagingMessagesRecordStatusBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        IntegrationsMessagingMessage
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
