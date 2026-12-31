from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.employee_secondary_managers_employee_secondary_manager import (
    EmployeeSecondaryManagersEmployeeSecondaryManager,
)
from ...types import Response


def _get_kwargs(
    id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/2027-01-01/resources/employee_secondary_managers/employee_secondary_managers/{id}".format(
            id=quote(str(id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> EmployeeSecondaryManagersEmployeeSecondaryManager | None:
    if response.status_code == 200:
        response_200 = EmployeeSecondaryManagersEmployeeSecondaryManager.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[EmployeeSecondaryManagersEmployeeSecondaryManager]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: str,
    *,
    client: AuthenticatedClient,
) -> Response[EmployeeSecondaryManagersEmployeeSecondaryManager]:
    """Reads a single Employee secondary manager

     Get secondary managers: the people an employee also reports to, besides their direct manager. Only
    rows where you can see both people are returned.

    Args:
        id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[EmployeeSecondaryManagersEmployeeSecondaryManager]
    """

    kwargs = _get_kwargs(
        id=id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: str,
    *,
    client: AuthenticatedClient,
) -> EmployeeSecondaryManagersEmployeeSecondaryManager | None:
    """Reads a single Employee secondary manager

     Get secondary managers: the people an employee also reports to, besides their direct manager. Only
    rows where you can see both people are returned.

    Args:
        id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        EmployeeSecondaryManagersEmployeeSecondaryManager
    """

    return sync_detailed(
        id=id,
        client=client,
    ).parsed


async def asyncio_detailed(
    id: str,
    *,
    client: AuthenticatedClient,
) -> Response[EmployeeSecondaryManagersEmployeeSecondaryManager]:
    """Reads a single Employee secondary manager

     Get secondary managers: the people an employee also reports to, besides their direct manager. Only
    rows where you can see both people are returned.

    Args:
        id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[EmployeeSecondaryManagersEmployeeSecondaryManager]
    """

    kwargs = _get_kwargs(
        id=id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: str,
    *,
    client: AuthenticatedClient,
) -> EmployeeSecondaryManagersEmployeeSecondaryManager | None:
    """Reads a single Employee secondary manager

     Get secondary managers: the people an employee also reports to, besides their direct manager. Only
    rows where you can see both people are returned.

    Args:
        id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        EmployeeSecondaryManagersEmployeeSecondaryManager
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
        )
    ).parsed
