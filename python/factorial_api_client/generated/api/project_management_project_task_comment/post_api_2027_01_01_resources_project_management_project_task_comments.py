from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.post_api_20270101_resources_project_management_project_task_comments_body import (
    PostApi20270101ResourcesProjectManagementProjectTaskCommentsBody,
)
from ...models.project_management_project_task_comment import ProjectManagementProjectTaskComment
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: PostApi20270101ResourcesProjectManagementProjectTaskCommentsBody | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/2027-01-01/resources/project_management/project_task_comments",
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ProjectManagementProjectTaskComment | None:
    if response.status_code == 201:
        response_201 = ProjectManagementProjectTaskComment.from_dict(response.json())

        return response_201

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ProjectManagementProjectTaskComment]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: PostApi20270101ResourcesProjectManagementProjectTaskCommentsBody | Unset = UNSET,
) -> Response[ProjectManagementProjectTaskComment]:
    """Creates a Project task comment

     Adds a comment to a project task and returns it. Whoever can read the task can comment on it.

    Only tasks with a `work_item_id` are supported. The ones with a `task_id` answer a validation error,
    however recent they are.

    Args:
        body (PostApi20270101ResourcesProjectManagementProjectTaskCommentsBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProjectManagementProjectTaskComment]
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
    body: PostApi20270101ResourcesProjectManagementProjectTaskCommentsBody | Unset = UNSET,
) -> ProjectManagementProjectTaskComment | None:
    """Creates a Project task comment

     Adds a comment to a project task and returns it. Whoever can read the task can comment on it.

    Only tasks with a `work_item_id` are supported. The ones with a `task_id` answer a validation error,
    however recent they are.

    Args:
        body (PostApi20270101ResourcesProjectManagementProjectTaskCommentsBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProjectManagementProjectTaskComment
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: PostApi20270101ResourcesProjectManagementProjectTaskCommentsBody | Unset = UNSET,
) -> Response[ProjectManagementProjectTaskComment]:
    """Creates a Project task comment

     Adds a comment to a project task and returns it. Whoever can read the task can comment on it.

    Only tasks with a `work_item_id` are supported. The ones with a `task_id` answer a validation error,
    however recent they are.

    Args:
        body (PostApi20270101ResourcesProjectManagementProjectTaskCommentsBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProjectManagementProjectTaskComment]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: PostApi20270101ResourcesProjectManagementProjectTaskCommentsBody | Unset = UNSET,
) -> ProjectManagementProjectTaskComment | None:
    """Creates a Project task comment

     Adds a comment to a project task and returns it. Whoever can read the task can comment on it.

    Only tasks with a `work_item_id` are supported. The ones with a `task_id` answer a validation error,
    however recent they are.

    Args:
        body (PostApi20270101ResourcesProjectManagementProjectTaskCommentsBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProjectManagementProjectTaskComment
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
