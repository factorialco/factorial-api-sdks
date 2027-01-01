from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.post_api_20270101_resources_timeoff_leaves_bulk_update_body import (
    PostApi20270101ResourcesTimeoffLeavesBulkUpdateBody,
)
from ...models.timeoff_leave import TimeoffLeave
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: PostApi20270101ResourcesTimeoffLeavesBulkUpdateBody | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/2027-01-01/resources/timeoff/leaves/bulk_update",
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> list[TimeoffLeave] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = TimeoffLeave.from_dict(response_200_item_data)

            response_200.append(response_200_item)

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[list[TimeoffLeave]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: PostApi20270101ResourcesTimeoffLeavesBulkUpdateBody | Unset = UNSET,
) -> Response[list[TimeoffLeave]]:
    """Bulk updates a Leave

     Edits several time-off leaves in one call with the same validations as editing one. It cannot
    approve a leave nor skip validations. All or nothing — if any edit is refused, none are applied, and
    the error names it as `leaves[N]`.

    Args:
        body (PostApi20270101ResourcesTimeoffLeavesBulkUpdateBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[TimeoffLeave]]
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
    body: PostApi20270101ResourcesTimeoffLeavesBulkUpdateBody | Unset = UNSET,
) -> list[TimeoffLeave] | None:
    """Bulk updates a Leave

     Edits several time-off leaves in one call with the same validations as editing one. It cannot
    approve a leave nor skip validations. All or nothing — if any edit is refused, none are applied, and
    the error names it as `leaves[N]`.

    Args:
        body (PostApi20270101ResourcesTimeoffLeavesBulkUpdateBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[TimeoffLeave]
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: PostApi20270101ResourcesTimeoffLeavesBulkUpdateBody | Unset = UNSET,
) -> Response[list[TimeoffLeave]]:
    """Bulk updates a Leave

     Edits several time-off leaves in one call with the same validations as editing one. It cannot
    approve a leave nor skip validations. All or nothing — if any edit is refused, none are applied, and
    the error names it as `leaves[N]`.

    Args:
        body (PostApi20270101ResourcesTimeoffLeavesBulkUpdateBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[TimeoffLeave]]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: PostApi20270101ResourcesTimeoffLeavesBulkUpdateBody | Unset = UNSET,
) -> list[TimeoffLeave] | None:
    """Bulk updates a Leave

     Edits several time-off leaves in one call with the same validations as editing one. It cannot
    approve a leave nor skip validations. All or nothing — if any edit is refused, none are applied, and
    the error names it as `leaves[N]`.

    Args:
        body (PostApi20270101ResourcesTimeoffLeavesBulkUpdateBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[TimeoffLeave]
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
