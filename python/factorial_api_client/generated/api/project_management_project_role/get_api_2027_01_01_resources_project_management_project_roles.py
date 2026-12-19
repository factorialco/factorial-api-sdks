from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.get_api_20270101_resources_project_management_project_roles_response_200 import (
    GetApi20270101ResourcesProjectManagementProjectRolesResponse200,
)
from ...models.get_api_20270101_resources_project_management_project_roles_roles import (
    GetApi20270101ResourcesProjectManagementProjectRolesRoles,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    ids: list[str] | Unset = UNSET,
    employee_ids: list[str] | Unset = UNSET,
    project_ids: list[str] | Unset = UNSET,
    roles: GetApi20270101ResourcesProjectManagementProjectRolesRoles | Unset = UNSET,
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

    json_project_ids: list[str] | Unset = UNSET
    if not isinstance(project_ids, Unset):
        json_project_ids = project_ids

    params["project_ids[]"] = json_project_ids

    json_roles: str | Unset = UNSET
    if not isinstance(roles, Unset):
        json_roles = roles.value

    params["roles[]"] = json_roles

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/2027-01-01/resources/project_management/project_roles",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | GetApi20270101ResourcesProjectManagementProjectRolesResponse200 | None:
    if response.status_code == 200:
        response_200 = GetApi20270101ResourcesProjectManagementProjectRolesResponse200.from_dict(
            response.json()
        )

        return response_200

    if response.status_code == 400:
        response_400 = ErrorResponse.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = ErrorResponse.from_dict(response.json())

        return response_401

    if response.status_code == 402:
        response_402 = ErrorResponse.from_dict(response.json())

        return response_402

    if response.status_code == 403:
        response_403 = ErrorResponse.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = ErrorResponse.from_dict(response.json())

        return response_404

    if response.status_code == 409:
        response_409 = ErrorResponse.from_dict(response.json())

        return response_409

    if response.status_code == 410:
        response_410 = ErrorResponse.from_dict(response.json())

        return response_410

    if response.status_code == 422:
        response_422 = ErrorResponse.from_dict(response.json())

        return response_422

    if response.status_code == 428:
        response_428 = ErrorResponse.from_dict(response.json())

        return response_428

    if response.status_code == 500:
        response_500 = ErrorResponse.from_dict(response.json())

        return response_500

    if response.status_code == 502:
        response_502 = ErrorResponse.from_dict(response.json())

        return response_502

    if response.status_code == 504:
        response_504 = ErrorResponse.from_dict(response.json())

        return response_504

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ErrorResponse | GetApi20270101ResourcesProjectManagementProjectRolesResponse200]:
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
    project_ids: list[str] | Unset = UNSET,
    roles: GetApi20270101ResourcesProjectManagementProjectRolesRoles | Unset = UNSET,
) -> Response[ErrorResponse | GetApi20270101ResourcesProjectManagementProjectRolesResponse200]:
    """Reads all Project roles

     ###### **What does it do?**
    This endpoint reads and retrieves the roles employees hold in projects. You can utilize URL
    parameters to filter the results.
    ###### **Is it related to other entities?**
    A project role always relates an employee to a project. `owner` is shown as project admin in
    Factorial, `editor` as project manager and `viewer` as project viewer.
    ###### **Who can use it?**
    Only companies who have enabled the `projects_management` feature. Users only get the roles of the
    projects they can see.

    Args:
        ids (list[str] | Unset): Retrieve only the project roles that match the ids provided in
            the request. Example: ['4242', '4243'].
        employee_ids (list[str] | Unset): Retrieve only the project roles of the employee_ids
            provided in the request. Example: ['21', '22'].
        project_ids (list[str] | Unset): Retrieve only the project roles of the project_ids
            provided in the request. Example: ['314159'].
        roles (GetApi20270101ResourcesProjectManagementProjectRolesRoles | Unset): Retrieve only
            the project roles with any of the roles provided in the request. Can be `owner`, `editor`
            or `viewer`. Example: ['owner'].

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | GetApi20270101ResourcesProjectManagementProjectRolesResponse200]
    """

    kwargs = _get_kwargs(
        ids=ids,
        employee_ids=employee_ids,
        project_ids=project_ids,
        roles=roles,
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
    project_ids: list[str] | Unset = UNSET,
    roles: GetApi20270101ResourcesProjectManagementProjectRolesRoles | Unset = UNSET,
) -> ErrorResponse | GetApi20270101ResourcesProjectManagementProjectRolesResponse200 | None:
    """Reads all Project roles

     ###### **What does it do?**
    This endpoint reads and retrieves the roles employees hold in projects. You can utilize URL
    parameters to filter the results.
    ###### **Is it related to other entities?**
    A project role always relates an employee to a project. `owner` is shown as project admin in
    Factorial, `editor` as project manager and `viewer` as project viewer.
    ###### **Who can use it?**
    Only companies who have enabled the `projects_management` feature. Users only get the roles of the
    projects they can see.

    Args:
        ids (list[str] | Unset): Retrieve only the project roles that match the ids provided in
            the request. Example: ['4242', '4243'].
        employee_ids (list[str] | Unset): Retrieve only the project roles of the employee_ids
            provided in the request. Example: ['21', '22'].
        project_ids (list[str] | Unset): Retrieve only the project roles of the project_ids
            provided in the request. Example: ['314159'].
        roles (GetApi20270101ResourcesProjectManagementProjectRolesRoles | Unset): Retrieve only
            the project roles with any of the roles provided in the request. Can be `owner`, `editor`
            or `viewer`. Example: ['owner'].

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | GetApi20270101ResourcesProjectManagementProjectRolesResponse200
    """

    return sync_detailed(
        client=client,
        ids=ids,
        employee_ids=employee_ids,
        project_ids=project_ids,
        roles=roles,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    ids: list[str] | Unset = UNSET,
    employee_ids: list[str] | Unset = UNSET,
    project_ids: list[str] | Unset = UNSET,
    roles: GetApi20270101ResourcesProjectManagementProjectRolesRoles | Unset = UNSET,
) -> Response[ErrorResponse | GetApi20270101ResourcesProjectManagementProjectRolesResponse200]:
    """Reads all Project roles

     ###### **What does it do?**
    This endpoint reads and retrieves the roles employees hold in projects. You can utilize URL
    parameters to filter the results.
    ###### **Is it related to other entities?**
    A project role always relates an employee to a project. `owner` is shown as project admin in
    Factorial, `editor` as project manager and `viewer` as project viewer.
    ###### **Who can use it?**
    Only companies who have enabled the `projects_management` feature. Users only get the roles of the
    projects they can see.

    Args:
        ids (list[str] | Unset): Retrieve only the project roles that match the ids provided in
            the request. Example: ['4242', '4243'].
        employee_ids (list[str] | Unset): Retrieve only the project roles of the employee_ids
            provided in the request. Example: ['21', '22'].
        project_ids (list[str] | Unset): Retrieve only the project roles of the project_ids
            provided in the request. Example: ['314159'].
        roles (GetApi20270101ResourcesProjectManagementProjectRolesRoles | Unset): Retrieve only
            the project roles with any of the roles provided in the request. Can be `owner`, `editor`
            or `viewer`. Example: ['owner'].

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | GetApi20270101ResourcesProjectManagementProjectRolesResponse200]
    """

    kwargs = _get_kwargs(
        ids=ids,
        employee_ids=employee_ids,
        project_ids=project_ids,
        roles=roles,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    ids: list[str] | Unset = UNSET,
    employee_ids: list[str] | Unset = UNSET,
    project_ids: list[str] | Unset = UNSET,
    roles: GetApi20270101ResourcesProjectManagementProjectRolesRoles | Unset = UNSET,
) -> ErrorResponse | GetApi20270101ResourcesProjectManagementProjectRolesResponse200 | None:
    """Reads all Project roles

     ###### **What does it do?**
    This endpoint reads and retrieves the roles employees hold in projects. You can utilize URL
    parameters to filter the results.
    ###### **Is it related to other entities?**
    A project role always relates an employee to a project. `owner` is shown as project admin in
    Factorial, `editor` as project manager and `viewer` as project viewer.
    ###### **Who can use it?**
    Only companies who have enabled the `projects_management` feature. Users only get the roles of the
    projects they can see.

    Args:
        ids (list[str] | Unset): Retrieve only the project roles that match the ids provided in
            the request. Example: ['4242', '4243'].
        employee_ids (list[str] | Unset): Retrieve only the project roles of the employee_ids
            provided in the request. Example: ['21', '22'].
        project_ids (list[str] | Unset): Retrieve only the project roles of the project_ids
            provided in the request. Example: ['314159'].
        roles (GetApi20270101ResourcesProjectManagementProjectRolesRoles | Unset): Retrieve only
            the project roles with any of the roles provided in the request. Can be `owner`, `editor`
            or `viewer`. Example: ['owner'].

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | GetApi20270101ResourcesProjectManagementProjectRolesResponse200
    """

    return (
        await asyncio_detailed(
            client=client,
            ids=ids,
            employee_ids=employee_ids,
            project_ids=project_ids,
            roles=roles,
        )
    ).parsed
