from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.project_management_project_role import ProjectManagementProjectRole
from ...types import Response


def _get_kwargs(
    id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/2027-01-01/resources/project_management/project_roles/{id}".format(
            id=quote(str(id), safe=""),
        ),
    }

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
) -> Response[ProjectManagementProjectRole]:
    """Reads a single Project role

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
        id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProjectManagementProjectRole]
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
) -> ProjectManagementProjectRole | None:
    """Reads a single Project role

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
        id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProjectManagementProjectRole
    """

    return sync_detailed(
        id=id,
        client=client,
    ).parsed


async def asyncio_detailed(
    id: str,
    *,
    client: AuthenticatedClient,
) -> Response[ProjectManagementProjectRole]:
    """Reads a single Project role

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
        id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProjectManagementProjectRole]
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
) -> ProjectManagementProjectRole | None:
    """Reads a single Project role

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
        id (str):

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
        )
    ).parsed
