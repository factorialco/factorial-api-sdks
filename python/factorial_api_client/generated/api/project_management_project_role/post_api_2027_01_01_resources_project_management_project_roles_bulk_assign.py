from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.post_api_20270101_resources_project_management_project_roles_bulk_assign_body import (
    PostApi20270101ResourcesProjectManagementProjectRolesBulkAssignBody,
)
from ...models.project_management_project_role import ProjectManagementProjectRole
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: PostApi20270101ResourcesProjectManagementProjectRolesBulkAssignBody | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/2027-01-01/resources/project_management/project_roles/bulk_assign",
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | list[ProjectManagementProjectRole] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = ProjectManagementProjectRole.from_dict(response_200_item_data)

            response_200.append(response_200_item)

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
) -> Response[ErrorResponse | list[ProjectManagementProjectRole]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: PostApi20270101ResourcesProjectManagementProjectRolesBulkAssignBody | Unset = UNSET,
) -> Response[ErrorResponse | list[ProjectManagementProjectRole]]:
    """Bulk assigns a Project role

     ###### **What does it do?**
    This assigns roles to employees in one or more projects. An employee who already holds a role in the
    project gets the new role instead. Employees not listed keep their current roles.
    ###### **Who can use it?**
    Only companies who have enabled the `projects_management` feature. Assigning owners needs permission
    to manage the owners of every project in the request, and assigning editors or viewers needs
    permission to manage the project's members.

    Args:
        body (PostApi20270101ResourcesProjectManagementProjectRolesBulkAssignBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | list[ProjectManagementProjectRole]]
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
    body: PostApi20270101ResourcesProjectManagementProjectRolesBulkAssignBody | Unset = UNSET,
) -> ErrorResponse | list[ProjectManagementProjectRole] | None:
    """Bulk assigns a Project role

     ###### **What does it do?**
    This assigns roles to employees in one or more projects. An employee who already holds a role in the
    project gets the new role instead. Employees not listed keep their current roles.
    ###### **Who can use it?**
    Only companies who have enabled the `projects_management` feature. Assigning owners needs permission
    to manage the owners of every project in the request, and assigning editors or viewers needs
    permission to manage the project's members.

    Args:
        body (PostApi20270101ResourcesProjectManagementProjectRolesBulkAssignBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | list[ProjectManagementProjectRole]
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: PostApi20270101ResourcesProjectManagementProjectRolesBulkAssignBody | Unset = UNSET,
) -> Response[ErrorResponse | list[ProjectManagementProjectRole]]:
    """Bulk assigns a Project role

     ###### **What does it do?**
    This assigns roles to employees in one or more projects. An employee who already holds a role in the
    project gets the new role instead. Employees not listed keep their current roles.
    ###### **Who can use it?**
    Only companies who have enabled the `projects_management` feature. Assigning owners needs permission
    to manage the owners of every project in the request, and assigning editors or viewers needs
    permission to manage the project's members.

    Args:
        body (PostApi20270101ResourcesProjectManagementProjectRolesBulkAssignBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | list[ProjectManagementProjectRole]]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: PostApi20270101ResourcesProjectManagementProjectRolesBulkAssignBody | Unset = UNSET,
) -> ErrorResponse | list[ProjectManagementProjectRole] | None:
    """Bulk assigns a Project role

     ###### **What does it do?**
    This assigns roles to employees in one or more projects. An employee who already holds a role in the
    project gets the new role instead. Employees not listed keep their current roles.
    ###### **Who can use it?**
    Only companies who have enabled the `projects_management` feature. Assigning owners needs permission
    to manage the owners of every project in the request, and assigning editors or viewers needs
    permission to manage the project's members.

    Args:
        body (PostApi20270101ResourcesProjectManagementProjectRolesBulkAssignBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | list[ProjectManagementProjectRole]
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
