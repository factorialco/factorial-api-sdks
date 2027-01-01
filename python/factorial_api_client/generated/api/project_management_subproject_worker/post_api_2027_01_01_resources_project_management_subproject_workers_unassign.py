from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.post_api_20270101_resources_project_management_subproject_workers_unassign_body import (
    PostApi20270101ResourcesProjectManagementSubprojectWorkersUnassignBody,
)
from ...models.project_management_subproject_worker import ProjectManagementSubprojectWorker
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: PostApi20270101ResourcesProjectManagementSubprojectWorkersUnassignBody | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/2027-01-01/resources/project_management/subproject_workers/unassign",
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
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
    *,
    client: AuthenticatedClient,
    body: PostApi20270101ResourcesProjectManagementSubprojectWorkersUnassignBody | Unset = UNSET,
) -> Response[ProjectManagementSubprojectWorker]:
    """Unassigns a Subproject worker

     ###### **What does it do?**
    This unassigns a subproject worker from its subproject. The subproject worker is kept as
    `unassigned`. It fails with a 422 that names the tasks when the employee still holds open (not done
    or discarded) tasks in the subproject: assigning someone to a task in a subproject assigns them to
    the subproject, so remove them from those tasks first.
    ###### **Who can use it?**
    Only companies in the phase assignment beta who have enabled the `projects_with_subprojects`
    feature, and users with a role in the project owning the subproject.

    Args:
        body (PostApi20270101ResourcesProjectManagementSubprojectWorkersUnassignBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProjectManagementSubprojectWorker]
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
    body: PostApi20270101ResourcesProjectManagementSubprojectWorkersUnassignBody | Unset = UNSET,
) -> ProjectManagementSubprojectWorker | None:
    """Unassigns a Subproject worker

     ###### **What does it do?**
    This unassigns a subproject worker from its subproject. The subproject worker is kept as
    `unassigned`. It fails with a 422 that names the tasks when the employee still holds open (not done
    or discarded) tasks in the subproject: assigning someone to a task in a subproject assigns them to
    the subproject, so remove them from those tasks first.
    ###### **Who can use it?**
    Only companies in the phase assignment beta who have enabled the `projects_with_subprojects`
    feature, and users with a role in the project owning the subproject.

    Args:
        body (PostApi20270101ResourcesProjectManagementSubprojectWorkersUnassignBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProjectManagementSubprojectWorker
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: PostApi20270101ResourcesProjectManagementSubprojectWorkersUnassignBody | Unset = UNSET,
) -> Response[ProjectManagementSubprojectWorker]:
    """Unassigns a Subproject worker

     ###### **What does it do?**
    This unassigns a subproject worker from its subproject. The subproject worker is kept as
    `unassigned`. It fails with a 422 that names the tasks when the employee still holds open (not done
    or discarded) tasks in the subproject: assigning someone to a task in a subproject assigns them to
    the subproject, so remove them from those tasks first.
    ###### **Who can use it?**
    Only companies in the phase assignment beta who have enabled the `projects_with_subprojects`
    feature, and users with a role in the project owning the subproject.

    Args:
        body (PostApi20270101ResourcesProjectManagementSubprojectWorkersUnassignBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProjectManagementSubprojectWorker]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: PostApi20270101ResourcesProjectManagementSubprojectWorkersUnassignBody | Unset = UNSET,
) -> ProjectManagementSubprojectWorker | None:
    """Unassigns a Subproject worker

     ###### **What does it do?**
    This unassigns a subproject worker from its subproject. The subproject worker is kept as
    `unassigned`. It fails with a 422 that names the tasks when the employee still holds open (not done
    or discarded) tasks in the subproject: assigning someone to a task in a subproject assigns them to
    the subproject, so remove them from those tasks first.
    ###### **Who can use it?**
    Only companies in the phase assignment beta who have enabled the `projects_with_subprojects`
    feature, and users with a role in the project owning the subproject.

    Args:
        body (PostApi20270101ResourcesProjectManagementSubprojectWorkersUnassignBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProjectManagementSubprojectWorker
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
