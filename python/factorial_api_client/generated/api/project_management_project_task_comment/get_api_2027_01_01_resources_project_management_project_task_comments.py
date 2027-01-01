from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_api_20270101_resources_project_management_project_task_comments_response_200 import (
    GetApi20270101ResourcesProjectManagementProjectTaskCommentsResponse200,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    project_task_ids: list[str] | Unset = UNSET,
    ids: list[str] | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_project_task_ids: list[str] | Unset = UNSET
    if not isinstance(project_task_ids, Unset):
        json_project_task_ids = project_task_ids

    params["project_task_ids[]"] = json_project_task_ids

    json_ids: list[str] | Unset = UNSET
    if not isinstance(ids, Unset):
        json_ids = ids

    params["ids[]"] = json_ids

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/2027-01-01/resources/project_management/project_task_comments",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> GetApi20270101ResourcesProjectManagementProjectTaskCommentsResponse200 | None:
    if response.status_code == 200:
        response_200 = (
            GetApi20270101ResourcesProjectManagementProjectTaskCommentsResponse200.from_dict(
                response.json()
            )
        )

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[GetApi20270101ResourcesProjectManagementProjectTaskCommentsResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    project_task_ids: list[str] | Unset = UNSET,
    ids: list[str] | Unset = UNSET,
) -> Response[GetApi20270101ResourcesProjectManagementProjectTaskCommentsResponse200]:
    """Reads all Project task comments

     Lists the comments of one or more project tasks, or the comments with the given `ids`. With cursors,
    they come in the order they were added. With `page`, the newest come first. Deleted and internal
    comments are not returned, and a task you cannot see is left out.

    Only tasks with a `work_item_id` are supported. The ones with a `task_id` return no comments,
    however recent they are.

    Args:
        project_task_ids (list[str] | Unset): Identifiers of the project tasks to read, up to 100.
            Required unless `ids` is sent. Example: ['1', '2'].
        ids (list[str] | Unset): Retrieve only the comments with these identifiers, up to 100.
            Example: ['1'].

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetApi20270101ResourcesProjectManagementProjectTaskCommentsResponse200]
    """

    kwargs = _get_kwargs(
        project_task_ids=project_task_ids,
        ids=ids,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    project_task_ids: list[str] | Unset = UNSET,
    ids: list[str] | Unset = UNSET,
) -> GetApi20270101ResourcesProjectManagementProjectTaskCommentsResponse200 | None:
    """Reads all Project task comments

     Lists the comments of one or more project tasks, or the comments with the given `ids`. With cursors,
    they come in the order they were added. With `page`, the newest come first. Deleted and internal
    comments are not returned, and a task you cannot see is left out.

    Only tasks with a `work_item_id` are supported. The ones with a `task_id` return no comments,
    however recent they are.

    Args:
        project_task_ids (list[str] | Unset): Identifiers of the project tasks to read, up to 100.
            Required unless `ids` is sent. Example: ['1', '2'].
        ids (list[str] | Unset): Retrieve only the comments with these identifiers, up to 100.
            Example: ['1'].

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetApi20270101ResourcesProjectManagementProjectTaskCommentsResponse200
    """

    return sync_detailed(
        client=client,
        project_task_ids=project_task_ids,
        ids=ids,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    project_task_ids: list[str] | Unset = UNSET,
    ids: list[str] | Unset = UNSET,
) -> Response[GetApi20270101ResourcesProjectManagementProjectTaskCommentsResponse200]:
    """Reads all Project task comments

     Lists the comments of one or more project tasks, or the comments with the given `ids`. With cursors,
    they come in the order they were added. With `page`, the newest come first. Deleted and internal
    comments are not returned, and a task you cannot see is left out.

    Only tasks with a `work_item_id` are supported. The ones with a `task_id` return no comments,
    however recent they are.

    Args:
        project_task_ids (list[str] | Unset): Identifiers of the project tasks to read, up to 100.
            Required unless `ids` is sent. Example: ['1', '2'].
        ids (list[str] | Unset): Retrieve only the comments with these identifiers, up to 100.
            Example: ['1'].

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetApi20270101ResourcesProjectManagementProjectTaskCommentsResponse200]
    """

    kwargs = _get_kwargs(
        project_task_ids=project_task_ids,
        ids=ids,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    project_task_ids: list[str] | Unset = UNSET,
    ids: list[str] | Unset = UNSET,
) -> GetApi20270101ResourcesProjectManagementProjectTaskCommentsResponse200 | None:
    """Reads all Project task comments

     Lists the comments of one or more project tasks, or the comments with the given `ids`. With cursors,
    they come in the order they were added. With `page`, the newest come first. Deleted and internal
    comments are not returned, and a task you cannot see is left out.

    Only tasks with a `work_item_id` are supported. The ones with a `task_id` return no comments,
    however recent they are.

    Args:
        project_task_ids (list[str] | Unset): Identifiers of the project tasks to read, up to 100.
            Required unless `ids` is sent. Example: ['1', '2'].
        ids (list[str] | Unset): Retrieve only the comments with these identifiers, up to 100.
            Example: ['1'].

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetApi20270101ResourcesProjectManagementProjectTaskCommentsResponse200
    """

    return (
        await asyncio_detailed(
            client=client,
            project_task_ids=project_task_ids,
            ids=ids,
        )
    ).parsed
