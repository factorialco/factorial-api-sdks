from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.project_management_project_role import ProjectManagementProjectRole
from ...models.put_api_20270101_resources_project_management_project_roles_id_body import (
    PutApi20270101ResourcesProjectManagementProjectRolesIdBody,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    id: str,
    *,
    body: PutApi20270101ResourcesProjectManagementProjectRolesIdBody | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/api/2027-01-01/resources/project_management/project_roles/{id}".format(
            id=quote(str(id), safe=""),
        ),
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ProjectManagementProjectRole | None:
    if response.status_code == 200:
        response_200 = ProjectManagementProjectRole.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ProjectManagementProjectRole]:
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
    body: PutApi20270101ResourcesProjectManagementProjectRolesIdBody | Unset = UNSET,
) -> Response[ProjectManagementProjectRole]:
    """Updates a Project role

     ###### **What does it do?**
    This changes the role an employee holds in a project.
    ###### **Who can use it?**
    Only companies who have enabled the `projects_management` feature, and users allowed to manage both
    the current and the new role in the project.

    Args:
        id (str):
        body (PutApi20270101ResourcesProjectManagementProjectRolesIdBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProjectManagementProjectRole]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: str,
    *,
    client: AuthenticatedClient,
    body: PutApi20270101ResourcesProjectManagementProjectRolesIdBody | Unset = UNSET,
) -> ProjectManagementProjectRole | None:
    """Updates a Project role

     ###### **What does it do?**
    This changes the role an employee holds in a project.
    ###### **Who can use it?**
    Only companies who have enabled the `projects_management` feature, and users allowed to manage both
    the current and the new role in the project.

    Args:
        id (str):
        body (PutApi20270101ResourcesProjectManagementProjectRolesIdBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProjectManagementProjectRole
    """

    return sync_detailed(
        id=id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    id: str,
    *,
    client: AuthenticatedClient,
    body: PutApi20270101ResourcesProjectManagementProjectRolesIdBody | Unset = UNSET,
) -> Response[ProjectManagementProjectRole]:
    """Updates a Project role

     ###### **What does it do?**
    This changes the role an employee holds in a project.
    ###### **Who can use it?**
    Only companies who have enabled the `projects_management` feature, and users allowed to manage both
    the current and the new role in the project.

    Args:
        id (str):
        body (PutApi20270101ResourcesProjectManagementProjectRolesIdBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProjectManagementProjectRole]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: str,
    *,
    client: AuthenticatedClient,
    body: PutApi20270101ResourcesProjectManagementProjectRolesIdBody | Unset = UNSET,
) -> ProjectManagementProjectRole | None:
    """Updates a Project role

     ###### **What does it do?**
    This changes the role an employee holds in a project.
    ###### **Who can use it?**
    Only companies who have enabled the `projects_management` feature, and users allowed to manage both
    the current and the new role in the project.

    Args:
        id (str):
        body (PutApi20270101ResourcesProjectManagementProjectRolesIdBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProjectManagementProjectRole
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            body=body,
        )
    ).parsed
