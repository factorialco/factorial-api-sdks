from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.locations_employees_location import LocationsEmployeesLocation
from ...models.post_api_20270101_resources_locations_employees_locations_bulk_assign_body import (
    PostApi20270101ResourcesLocationsEmployeesLocationsBulkAssignBody,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: PostApi20270101ResourcesLocationsEmployeesLocationsBulkAssignBody | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/2027-01-01/resources/locations/employees_locations/bulk_assign",
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> list[LocationsEmployeesLocation] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = LocationsEmployeesLocation.from_dict(response_200_item_data)

            response_200.append(response_200_item)

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[list[LocationsEmployeesLocation]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: PostApi20270101ResourcesLocationsEmployeesLocationsBulkAssignBody | Unset = UNSET,
) -> Response[list[LocationsEmployeesLocation]]:
    """Replace an employee's workplace assignments

     Assign exactly the supplied workplaces and remove other assignments. The list must retain the
    current default workplace. The response contains the complete resulting assignment list, including
    unchanged assignments. To replace the default, assign its replacement, set that assignment as
    default, then remove the old workplace.

    Args:
        body (PostApi20270101ResourcesLocationsEmployeesLocationsBulkAssignBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[LocationsEmployeesLocation]]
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
    body: PostApi20270101ResourcesLocationsEmployeesLocationsBulkAssignBody | Unset = UNSET,
) -> list[LocationsEmployeesLocation] | None:
    """Replace an employee's workplace assignments

     Assign exactly the supplied workplaces and remove other assignments. The list must retain the
    current default workplace. The response contains the complete resulting assignment list, including
    unchanged assignments. To replace the default, assign its replacement, set that assignment as
    default, then remove the old workplace.

    Args:
        body (PostApi20270101ResourcesLocationsEmployeesLocationsBulkAssignBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[LocationsEmployeesLocation]
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: PostApi20270101ResourcesLocationsEmployeesLocationsBulkAssignBody | Unset = UNSET,
) -> Response[list[LocationsEmployeesLocation]]:
    """Replace an employee's workplace assignments

     Assign exactly the supplied workplaces and remove other assignments. The list must retain the
    current default workplace. The response contains the complete resulting assignment list, including
    unchanged assignments. To replace the default, assign its replacement, set that assignment as
    default, then remove the old workplace.

    Args:
        body (PostApi20270101ResourcesLocationsEmployeesLocationsBulkAssignBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[LocationsEmployeesLocation]]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: PostApi20270101ResourcesLocationsEmployeesLocationsBulkAssignBody | Unset = UNSET,
) -> list[LocationsEmployeesLocation] | None:
    """Replace an employee's workplace assignments

     Assign exactly the supplied workplaces and remove other assignments. The list must retain the
    current default workplace. The response contains the complete resulting assignment list, including
    unchanged assignments. To replace the default, assign its replacement, set that assignment as
    default, then remove the old workplace.

    Args:
        body (PostApi20270101ResourcesLocationsEmployeesLocationsBulkAssignBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[LocationsEmployeesLocation]
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
