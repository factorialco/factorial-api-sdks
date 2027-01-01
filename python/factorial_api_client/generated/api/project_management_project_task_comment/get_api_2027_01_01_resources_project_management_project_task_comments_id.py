from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.project_management_project_task_comment import ProjectManagementProjectTaskComment
from ...types import Response


def _get_kwargs(
    id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/2027-01-01/resources/project_management/project_task_comments/{id}".format(
            id=quote(str(id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ProjectManagementProjectTaskComment | None:
    if response.status_code == 200:
        response_200 = ProjectManagementProjectTaskComment.from_dict(response.json())

        return response_200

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
    id: str,
    *,
    client: AuthenticatedClient,
) -> Response[ProjectManagementProjectTaskComment]:
    """Reads a single Project task comment

     Lists the comments of one or more project tasks, or the comments with the given `ids`. With cursors,
    they come in the order they were added. With `page`, the newest come first. Deleted and internal
    comments are not returned, and a task you cannot see is left out.

    Only tasks with a `work_item_id` are supported. The ones with a `task_id` return no comments,
    however recent they are.

    Args:
        id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProjectManagementProjectTaskComment]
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
) -> ProjectManagementProjectTaskComment | None:
    """Reads a single Project task comment

     Lists the comments of one or more project tasks, or the comments with the given `ids`. With cursors,
    they come in the order they were added. With `page`, the newest come first. Deleted and internal
    comments are not returned, and a task you cannot see is left out.

    Only tasks with a `work_item_id` are supported. The ones with a `task_id` return no comments,
    however recent they are.

    Args:
        id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProjectManagementProjectTaskComment
    """

    return sync_detailed(
        id=id,
        client=client,
    ).parsed


async def asyncio_detailed(
    id: str,
    *,
    client: AuthenticatedClient,
) -> Response[ProjectManagementProjectTaskComment]:
    """Reads a single Project task comment

     Lists the comments of one or more project tasks, or the comments with the given `ids`. With cursors,
    they come in the order they were added. With `page`, the newest come first. Deleted and internal
    comments are not returned, and a task you cannot see is left out.

    Only tasks with a `work_item_id` are supported. The ones with a `task_id` return no comments,
    however recent they are.

    Args:
        id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProjectManagementProjectTaskComment]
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
) -> ProjectManagementProjectTaskComment | None:
    """Reads a single Project task comment

     Lists the comments of one or more project tasks, or the comments with the given `ids`. With cursors,
    they come in the order they were added. With `page`, the newest come first. Deleted and internal
    comments are not returned, and a task you cannot see is left out.

    Only tasks with a `work_item_id` are supported. The ones with a `task_id` return no comments,
    however recent they are.

    Args:
        id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProjectManagementProjectTaskComment
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
        )
    ).parsed
