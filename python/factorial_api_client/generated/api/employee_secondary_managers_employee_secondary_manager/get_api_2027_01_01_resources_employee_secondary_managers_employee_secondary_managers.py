from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_api_20270101_resources_employee_secondary_managers_employee_secondary_managers_response_200 import (
    GetApi20270101ResourcesEmployeeSecondaryManagersEmployeeSecondaryManagersResponse200,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    ids: list[str] | Unset = UNSET,
    employee_ids: list[str] | Unset = UNSET,
    secondary_manager_ids: list[str] | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_ids: list[str] | Unset = UNSET
    if not isinstance(ids, Unset):
        json_ids = ids

    params["ids[]"] = json_ids

    json_employee_ids: list[str] | Unset = UNSET
    if not isinstance(employee_ids, Unset):
        json_employee_ids = employee_ids

    params["employee_ids[]"] = json_employee_ids

    json_secondary_manager_ids: list[str] | Unset = UNSET
    if not isinstance(secondary_manager_ids, Unset):
        json_secondary_manager_ids = secondary_manager_ids

    params["secondary_manager_ids[]"] = json_secondary_manager_ids

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/2027-01-01/resources/employee_secondary_managers/employee_secondary_managers",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> GetApi20270101ResourcesEmployeeSecondaryManagersEmployeeSecondaryManagersResponse200 | None:
    if response.status_code == 200:
        response_200 = GetApi20270101ResourcesEmployeeSecondaryManagersEmployeeSecondaryManagersResponse200.from_dict(
            response.json()
        )

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[GetApi20270101ResourcesEmployeeSecondaryManagersEmployeeSecondaryManagersResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    ids: list[str] | Unset = UNSET,
    employee_ids: list[str] | Unset = UNSET,
    secondary_manager_ids: list[str] | Unset = UNSET,
) -> Response[GetApi20270101ResourcesEmployeeSecondaryManagersEmployeeSecondaryManagersResponse200]:
    """Reads all Employee secondary managers

     Get secondary managers: the people an employee also reports to, besides their direct manager. Only
    rows where you can see both people are returned.

    Args:
        ids (list[str] | Unset): Return only the secondary managers with these ids. Example:
            ['1'].
        employee_ids (list[str] | Unset): Return who these employees also report to. Example:
            ['10'].
        secondary_manager_ids (list[str] | Unset): Return who also reports to these employees.
            Example: ['12'].

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetApi20270101ResourcesEmployeeSecondaryManagersEmployeeSecondaryManagersResponse200]
    """

    kwargs = _get_kwargs(
        ids=ids,
        employee_ids=employee_ids,
        secondary_manager_ids=secondary_manager_ids,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    ids: list[str] | Unset = UNSET,
    employee_ids: list[str] | Unset = UNSET,
    secondary_manager_ids: list[str] | Unset = UNSET,
) -> GetApi20270101ResourcesEmployeeSecondaryManagersEmployeeSecondaryManagersResponse200 | None:
    """Reads all Employee secondary managers

     Get secondary managers: the people an employee also reports to, besides their direct manager. Only
    rows where you can see both people are returned.

    Args:
        ids (list[str] | Unset): Return only the secondary managers with these ids. Example:
            ['1'].
        employee_ids (list[str] | Unset): Return who these employees also report to. Example:
            ['10'].
        secondary_manager_ids (list[str] | Unset): Return who also reports to these employees.
            Example: ['12'].

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetApi20270101ResourcesEmployeeSecondaryManagersEmployeeSecondaryManagersResponse200
    """

    return sync_detailed(
        client=client,
        ids=ids,
        employee_ids=employee_ids,
        secondary_manager_ids=secondary_manager_ids,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    ids: list[str] | Unset = UNSET,
    employee_ids: list[str] | Unset = UNSET,
    secondary_manager_ids: list[str] | Unset = UNSET,
) -> Response[GetApi20270101ResourcesEmployeeSecondaryManagersEmployeeSecondaryManagersResponse200]:
    """Reads all Employee secondary managers

     Get secondary managers: the people an employee also reports to, besides their direct manager. Only
    rows where you can see both people are returned.

    Args:
        ids (list[str] | Unset): Return only the secondary managers with these ids. Example:
            ['1'].
        employee_ids (list[str] | Unset): Return who these employees also report to. Example:
            ['10'].
        secondary_manager_ids (list[str] | Unset): Return who also reports to these employees.
            Example: ['12'].

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetApi20270101ResourcesEmployeeSecondaryManagersEmployeeSecondaryManagersResponse200]
    """

    kwargs = _get_kwargs(
        ids=ids,
        employee_ids=employee_ids,
        secondary_manager_ids=secondary_manager_ids,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    ids: list[str] | Unset = UNSET,
    employee_ids: list[str] | Unset = UNSET,
    secondary_manager_ids: list[str] | Unset = UNSET,
) -> GetApi20270101ResourcesEmployeeSecondaryManagersEmployeeSecondaryManagersResponse200 | None:
    """Reads all Employee secondary managers

     Get secondary managers: the people an employee also reports to, besides their direct manager. Only
    rows where you can see both people are returned.

    Args:
        ids (list[str] | Unset): Return only the secondary managers with these ids. Example:
            ['1'].
        employee_ids (list[str] | Unset): Return who these employees also report to. Example:
            ['10'].
        secondary_manager_ids (list[str] | Unset): Return who also reports to these employees.
            Example: ['12'].

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetApi20270101ResourcesEmployeeSecondaryManagersEmployeeSecondaryManagersResponse200
    """

    return (
        await asyncio_detailed(
            client=client,
            ids=ids,
            employee_ids=employee_ids,
            secondary_manager_ids=secondary_manager_ids,
        )
    ).parsed
