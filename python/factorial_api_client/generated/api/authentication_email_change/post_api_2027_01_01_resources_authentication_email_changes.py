from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.authentication_email_change import AuthenticationEmailChange
from ...models.post_api_20270101_resources_authentication_email_changes_body import (
    PostApi20270101ResourcesAuthenticationEmailChangesBody,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: PostApi20270101ResourcesAuthenticationEmailChangesBody | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/2027-01-01/resources/authentication/email_changes",
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> AuthenticationEmailChange | None:
    if response.status_code == 201:
        response_201 = AuthenticationEmailChange.from_dict(response.json())

        return response_201

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[AuthenticationEmailChange]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: PostApi20270101ResourcesAuthenticationEmailChangesBody | Unset = UNSET,
) -> Response[AuthenticationEmailChange]:
    """Request a change of an employee's login email.

     Requests a change of the email the employee logs in with. Factorial sends a confirmation link to the
    new email, and the employee keeps logging in with the current one until the link is opened. When the
    new email belongs to a domain the company has verified, and automatic confirmation is turned on in
    the security settings, the change is applied straight away without confirmation.

    Args:
        body (PostApi20270101ResourcesAuthenticationEmailChangesBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AuthenticationEmailChange]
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
    body: PostApi20270101ResourcesAuthenticationEmailChangesBody | Unset = UNSET,
) -> AuthenticationEmailChange | None:
    """Request a change of an employee's login email.

     Requests a change of the email the employee logs in with. Factorial sends a confirmation link to the
    new email, and the employee keeps logging in with the current one until the link is opened. When the
    new email belongs to a domain the company has verified, and automatic confirmation is turned on in
    the security settings, the change is applied straight away without confirmation.

    Args:
        body (PostApi20270101ResourcesAuthenticationEmailChangesBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AuthenticationEmailChange
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: PostApi20270101ResourcesAuthenticationEmailChangesBody | Unset = UNSET,
) -> Response[AuthenticationEmailChange]:
    """Request a change of an employee's login email.

     Requests a change of the email the employee logs in with. Factorial sends a confirmation link to the
    new email, and the employee keeps logging in with the current one until the link is opened. When the
    new email belongs to a domain the company has verified, and automatic confirmation is turned on in
    the security settings, the change is applied straight away without confirmation.

    Args:
        body (PostApi20270101ResourcesAuthenticationEmailChangesBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AuthenticationEmailChange]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: PostApi20270101ResourcesAuthenticationEmailChangesBody | Unset = UNSET,
) -> AuthenticationEmailChange | None:
    """Request a change of an employee's login email.

     Requests a change of the email the employee logs in with. Factorial sends a confirmation link to the
    new email, and the employee keeps logging in with the current one until the link is opened. When the
    new email belongs to a domain the company has verified, and automatic confirmation is turned on in
    the security settings, the change is applied straight away without confirmation.

    Args:
        body (PostApi20270101ResourcesAuthenticationEmailChangesBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AuthenticationEmailChange
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
