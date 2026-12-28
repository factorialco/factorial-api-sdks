from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.project_management_subproject_worker import ProjectManagementSubprojectWorker
from ...types import Response


def _get_kwargs(
    id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/2027-01-01/resources/project_management/subproject_workers/{id}".format(
            id=quote(str(id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ProjectManagementSubprojectWorker | None:
    if response.status_code == 200:
        response_200 = ProjectManagementSubprojectWorker.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ProjectManagementSubprojectWorker]:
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
) -> Response[ProjectManagementSubprojectWorker]:
    """Reads a single Subproject worker

     ###### **What does it do?**
    This endpoint reads and retrieves a list of subproject workers. You can utilize URL parameters to
    filter the results.
    ###### **Is it related to other entities?**
    A subproject_worker is always related to a subproject and a project worker.
    ###### **Who can use it?**
    Only companies in the phase assignment beta who have enabled the `projects_with_subprojects`
    feature. Users only get the subproject workers of the project workers they can already see.

    Args:
        id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProjectManagementSubprojectWorker]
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
) -> ProjectManagementSubprojectWorker | None:
    """Reads a single Subproject worker

     ###### **What does it do?**
    This endpoint reads and retrieves a list of subproject workers. You can utilize URL parameters to
    filter the results.
    ###### **Is it related to other entities?**
    A subproject_worker is always related to a subproject and a project worker.
    ###### **Who can use it?**
    Only companies in the phase assignment beta who have enabled the `projects_with_subprojects`
    feature. Users only get the subproject workers of the project workers they can already see.

    Args:
        id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProjectManagementSubprojectWorker
    """

    return sync_detailed(
        id=id,
        client=client,
    ).parsed


async def asyncio_detailed(
    id: str,
    *,
    client: AuthenticatedClient,
) -> Response[ProjectManagementSubprojectWorker]:
    """Reads a single Subproject worker

     ###### **What does it do?**
    This endpoint reads and retrieves a list of subproject workers. You can utilize URL parameters to
    filter the results.
    ###### **Is it related to other entities?**
    A subproject_worker is always related to a subproject and a project worker.
    ###### **Who can use it?**
    Only companies in the phase assignment beta who have enabled the `projects_with_subprojects`
    feature. Users only get the subproject workers of the project workers they can already see.

    Args:
        id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProjectManagementSubprojectWorker]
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
) -> ProjectManagementSubprojectWorker | None:
    """Reads a single Subproject worker

     ###### **What does it do?**
    This endpoint reads and retrieves a list of subproject workers. You can utilize URL parameters to
    filter the results.
    ###### **Is it related to other entities?**
    A subproject_worker is always related to a subproject and a project worker.
    ###### **Who can use it?**
    Only companies in the phase assignment beta who have enabled the `projects_with_subprojects`
    feature. Users only get the subproject workers of the project workers they can already see.

    Args:
        id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProjectManagementSubprojectWorker
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
        )
    ).parsed
