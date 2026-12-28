from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.locations_employees_location import LocationsEmployeesLocation
from ...models.post_api_20270101_resources_locations_employees_locations_set_as_default_body import (
    PostApi20270101ResourcesLocationsEmployeesLocationsSetAsDefaultBody,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: PostApi20270101ResourcesLocationsEmployeesLocationsSetAsDefaultBody | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/2027-01-01/resources/locations/employees_locations/set_as_default",
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> LocationsEmployeesLocation | None:
    if response.status_code == 200:
        response_200 = LocationsEmployeesLocation.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[LocationsEmployeesLocation]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: PostApi20270101ResourcesLocationsEmployeesLocationsSetAsDefaultBody | Unset = UNSET,
) -> Response[LocationsEmployeesLocation]:
    """Set an employee's default workplace

     Make an existing workplace assignment the default and update the employee's default workplace.

    Args:
        body (PostApi20270101ResourcesLocationsEmployeesLocationsSetAsDefaultBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[LocationsEmployeesLocation]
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
    body: PostApi20270101ResourcesLocationsEmployeesLocationsSetAsDefaultBody | Unset = UNSET,
) -> LocationsEmployeesLocation | None:
    """Set an employee's default workplace

     Make an existing workplace assignment the default and update the employee's default workplace.

    Args:
        body (PostApi20270101ResourcesLocationsEmployeesLocationsSetAsDefaultBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        LocationsEmployeesLocation
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: PostApi20270101ResourcesLocationsEmployeesLocationsSetAsDefaultBody | Unset = UNSET,
) -> Response[LocationsEmployeesLocation]:
    """Set an employee's default workplace

     Make an existing workplace assignment the default and update the employee's default workplace.

    Args:
        body (PostApi20270101ResourcesLocationsEmployeesLocationsSetAsDefaultBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[LocationsEmployeesLocation]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: PostApi20270101ResourcesLocationsEmployeesLocationsSetAsDefaultBody | Unset = UNSET,
) -> LocationsEmployeesLocation | None:
    """Set an employee's default workplace

     Make an existing workplace assignment the default and update the employee's default workplace.

    Args:
        body (PostApi20270101ResourcesLocationsEmployeesLocationsSetAsDefaultBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        LocationsEmployeesLocation
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
