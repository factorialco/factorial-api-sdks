from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.get_api_20270101_resources_timeoff_leaves_response_200 import (
    GetApi20270101ResourcesTimeoffLeavesResponse200,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    ids: list[str] | Unset = UNSET,
    employee_ids: list[str] | Unset = UNSET,
    leave_type_id: list[str] | Unset = UNSET,
    to: str | Unset = UNSET,
    from_: str | Unset = UNSET,
    only_active: bool | Unset = UNSET,
    include_deleted_leaves: bool,
    updated_at_gteq: str | Unset = UNSET,
    updated_at_lteq: str | Unset = UNSET,
    approved: bool | Unset = UNSET,
    include_pending: bool | Unset = UNSET,
    include_leave_type: bool | Unset = UNSET,
    include_duration: bool | Unset = UNSET,
    include_duration_by_day: bool | Unset = UNSET,
    type_is_workable: bool | Unset = UNSET,
    type_is_payable: bool | Unset = UNSET,
    forced_finish_on: str | Unset = UNSET,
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

    json_leave_type_id: list[str] | Unset = UNSET
    if not isinstance(leave_type_id, Unset):
        json_leave_type_id = leave_type_id

    params["leave_type_id[]"] = json_leave_type_id

    params["to"] = to

    params["from"] = from_

    params["only_active"] = only_active

    params["include_deleted_leaves"] = include_deleted_leaves

    params["updated_at_gteq"] = updated_at_gteq

    params["updated_at_lteq"] = updated_at_lteq

    params["approved"] = approved

    params["include_pending"] = include_pending

    params["include_leave_type"] = include_leave_type

    params["include_duration"] = include_duration

    params["include_duration_by_day"] = include_duration_by_day

    params["type_is_workable"] = type_is_workable

    params["type_is_payable"] = type_is_payable

    params["forced_finish_on"] = forced_finish_on

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/2027-01-01/resources/timeoff/leaves",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | GetApi20270101ResourcesTimeoffLeavesResponse200 | None:
    if response.status_code == 200:
        response_200 = GetApi20270101ResourcesTimeoffLeavesResponse200.from_dict(response.json())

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
) -> Response[ErrorResponse | GetApi20270101ResourcesTimeoffLeavesResponse200]:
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
    leave_type_id: list[str] | Unset = UNSET,
    to: str | Unset = UNSET,
    from_: str | Unset = UNSET,
    only_active: bool | Unset = UNSET,
    include_deleted_leaves: bool,
    updated_at_gteq: str | Unset = UNSET,
    updated_at_lteq: str | Unset = UNSET,
    approved: bool | Unset = UNSET,
    include_pending: bool | Unset = UNSET,
    include_leave_type: bool | Unset = UNSET,
    include_duration: bool | Unset = UNSET,
    include_duration_by_day: bool | Unset = UNSET,
    type_is_workable: bool | Unset = UNSET,
    type_is_payable: bool | Unset = UNSET,
    forced_finish_on: str | Unset = UNSET,
) -> Response[ErrorResponse | GetApi20270101ResourcesTimeoffLeavesResponse200]:
    """Reads all Leaves

     Reads all Leaves

    Args:
        ids (list[str] | Unset): Return only the leaves with these ids. Example: ['1'].
        employee_ids (list[str] | Unset): Return only the leaves of these employees. Example:
            ['1'].
        leave_type_id (list[str] | Unset): Return only the leaves of these leave types. Despite
            the singular name it takes a list. Example: ['36'].
        to (str | Unset): Return only the leaves that had already started by this date (start date
            on or before it). Usable on its own; pair it with `from` for a window. Example:
            2028-09-30.
        from_ (str | Unset): Return only the leaves that had not finished before this date,
            meaning they end on or after it or have no end date at all. Usable on its own; pair it
            with `to` for a window. Example: 2028-09-01.
        only_active (bool | Unset): Retrieve only active leaves
        include_deleted_leaves (bool): Whether to include deleted leaves (not included by default
            if not specified) Example: True.
        updated_at_gteq (str | Unset): Return only the leaves last modified at or after this
            moment (ISO 8601). Deleting a leave counts as a modification; deleted leaves are returned
            only together with `include_deleted_leaves`. Example: 2028-03-01T00:00:00.000Z.
        updated_at_lteq (str | Unset): Return only the leaves last modified at or before this
            moment (ISO 8601). Pair it with `updated_at_gteq` for a window. Example:
            2028-03-31T23:59:59.999Z.
        approved (bool | Unset): Set to true for leaves that were approved, false for leaves that
            were rejected. Leave it unset for every leave whatever its decision. Combining `approved:
            true` with `include_pending: true` returns approved and still-pending leaves together.
            Example: True.
        include_pending (bool | Unset): Set to true to include leaves still awaiting a decision.
            On its own it returns ONLY the pending ones; alongside `approved: true` it returns
            approved and pending together. Example: True.
        include_leave_type (bool | Unset): Retrieve leave types
        include_duration (bool | Unset): Retrieve leave duration Example: True.
        include_duration_by_day (bool | Unset): Retrieve the per-day breakdown of the leave's
            duration (`duration_by_day_attributes`)
        type_is_workable (bool | Unset): Set to true for leaves whose leave type counts as worked
            time, false for those that do not. Leave it unset to get both.
        type_is_payable (bool | Unset): Set to true for leaves whose leave type is paid, false for
            unpaid ones. Leave it unset to get both.
        forced_finish_on (str | Unset): Caps the per-day duration walk at this date. For endless
            leaves (`finish_on = nil`) it pins the walk end; for closed leaves whose `finish_on` sits
            past this date it truncates the walk. Never extends a leave past its real `finish_on`.
            Must fall inside the read window (from/to or overlaps_range_from/overlaps_range_to).
            Example: 2028-09-30.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | GetApi20270101ResourcesTimeoffLeavesResponse200]
    """

    kwargs = _get_kwargs(
        ids=ids,
        employee_ids=employee_ids,
        leave_type_id=leave_type_id,
        to=to,
        from_=from_,
        only_active=only_active,
        include_deleted_leaves=include_deleted_leaves,
        updated_at_gteq=updated_at_gteq,
        updated_at_lteq=updated_at_lteq,
        approved=approved,
        include_pending=include_pending,
        include_leave_type=include_leave_type,
        include_duration=include_duration,
        include_duration_by_day=include_duration_by_day,
        type_is_workable=type_is_workable,
        type_is_payable=type_is_payable,
        forced_finish_on=forced_finish_on,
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
    leave_type_id: list[str] | Unset = UNSET,
    to: str | Unset = UNSET,
    from_: str | Unset = UNSET,
    only_active: bool | Unset = UNSET,
    include_deleted_leaves: bool,
    updated_at_gteq: str | Unset = UNSET,
    updated_at_lteq: str | Unset = UNSET,
    approved: bool | Unset = UNSET,
    include_pending: bool | Unset = UNSET,
    include_leave_type: bool | Unset = UNSET,
    include_duration: bool | Unset = UNSET,
    include_duration_by_day: bool | Unset = UNSET,
    type_is_workable: bool | Unset = UNSET,
    type_is_payable: bool | Unset = UNSET,
    forced_finish_on: str | Unset = UNSET,
) -> ErrorResponse | GetApi20270101ResourcesTimeoffLeavesResponse200 | None:
    """Reads all Leaves

     Reads all Leaves

    Args:
        ids (list[str] | Unset): Return only the leaves with these ids. Example: ['1'].
        employee_ids (list[str] | Unset): Return only the leaves of these employees. Example:
            ['1'].
        leave_type_id (list[str] | Unset): Return only the leaves of these leave types. Despite
            the singular name it takes a list. Example: ['36'].
        to (str | Unset): Return only the leaves that had already started by this date (start date
            on or before it). Usable on its own; pair it with `from` for a window. Example:
            2028-09-30.
        from_ (str | Unset): Return only the leaves that had not finished before this date,
            meaning they end on or after it or have no end date at all. Usable on its own; pair it
            with `to` for a window. Example: 2028-09-01.
        only_active (bool | Unset): Retrieve only active leaves
        include_deleted_leaves (bool): Whether to include deleted leaves (not included by default
            if not specified) Example: True.
        updated_at_gteq (str | Unset): Return only the leaves last modified at or after this
            moment (ISO 8601). Deleting a leave counts as a modification; deleted leaves are returned
            only together with `include_deleted_leaves`. Example: 2028-03-01T00:00:00.000Z.
        updated_at_lteq (str | Unset): Return only the leaves last modified at or before this
            moment (ISO 8601). Pair it with `updated_at_gteq` for a window. Example:
            2028-03-31T23:59:59.999Z.
        approved (bool | Unset): Set to true for leaves that were approved, false for leaves that
            were rejected. Leave it unset for every leave whatever its decision. Combining `approved:
            true` with `include_pending: true` returns approved and still-pending leaves together.
            Example: True.
        include_pending (bool | Unset): Set to true to include leaves still awaiting a decision.
            On its own it returns ONLY the pending ones; alongside `approved: true` it returns
            approved and pending together. Example: True.
        include_leave_type (bool | Unset): Retrieve leave types
        include_duration (bool | Unset): Retrieve leave duration Example: True.
        include_duration_by_day (bool | Unset): Retrieve the per-day breakdown of the leave's
            duration (`duration_by_day_attributes`)
        type_is_workable (bool | Unset): Set to true for leaves whose leave type counts as worked
            time, false for those that do not. Leave it unset to get both.
        type_is_payable (bool | Unset): Set to true for leaves whose leave type is paid, false for
            unpaid ones. Leave it unset to get both.
        forced_finish_on (str | Unset): Caps the per-day duration walk at this date. For endless
            leaves (`finish_on = nil`) it pins the walk end; for closed leaves whose `finish_on` sits
            past this date it truncates the walk. Never extends a leave past its real `finish_on`.
            Must fall inside the read window (from/to or overlaps_range_from/overlaps_range_to).
            Example: 2028-09-30.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | GetApi20270101ResourcesTimeoffLeavesResponse200
    """

    return sync_detailed(
        client=client,
        ids=ids,
        employee_ids=employee_ids,
        leave_type_id=leave_type_id,
        to=to,
        from_=from_,
        only_active=only_active,
        include_deleted_leaves=include_deleted_leaves,
        updated_at_gteq=updated_at_gteq,
        updated_at_lteq=updated_at_lteq,
        approved=approved,
        include_pending=include_pending,
        include_leave_type=include_leave_type,
        include_duration=include_duration,
        include_duration_by_day=include_duration_by_day,
        type_is_workable=type_is_workable,
        type_is_payable=type_is_payable,
        forced_finish_on=forced_finish_on,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    ids: list[str] | Unset = UNSET,
    employee_ids: list[str] | Unset = UNSET,
    leave_type_id: list[str] | Unset = UNSET,
    to: str | Unset = UNSET,
    from_: str | Unset = UNSET,
    only_active: bool | Unset = UNSET,
    include_deleted_leaves: bool,
    updated_at_gteq: str | Unset = UNSET,
    updated_at_lteq: str | Unset = UNSET,
    approved: bool | Unset = UNSET,
    include_pending: bool | Unset = UNSET,
    include_leave_type: bool | Unset = UNSET,
    include_duration: bool | Unset = UNSET,
    include_duration_by_day: bool | Unset = UNSET,
    type_is_workable: bool | Unset = UNSET,
    type_is_payable: bool | Unset = UNSET,
    forced_finish_on: str | Unset = UNSET,
) -> Response[ErrorResponse | GetApi20270101ResourcesTimeoffLeavesResponse200]:
    """Reads all Leaves

     Reads all Leaves

    Args:
        ids (list[str] | Unset): Return only the leaves with these ids. Example: ['1'].
        employee_ids (list[str] | Unset): Return only the leaves of these employees. Example:
            ['1'].
        leave_type_id (list[str] | Unset): Return only the leaves of these leave types. Despite
            the singular name it takes a list. Example: ['36'].
        to (str | Unset): Return only the leaves that had already started by this date (start date
            on or before it). Usable on its own; pair it with `from` for a window. Example:
            2028-09-30.
        from_ (str | Unset): Return only the leaves that had not finished before this date,
            meaning they end on or after it or have no end date at all. Usable on its own; pair it
            with `to` for a window. Example: 2028-09-01.
        only_active (bool | Unset): Retrieve only active leaves
        include_deleted_leaves (bool): Whether to include deleted leaves (not included by default
            if not specified) Example: True.
        updated_at_gteq (str | Unset): Return only the leaves last modified at or after this
            moment (ISO 8601). Deleting a leave counts as a modification; deleted leaves are returned
            only together with `include_deleted_leaves`. Example: 2028-03-01T00:00:00.000Z.
        updated_at_lteq (str | Unset): Return only the leaves last modified at or before this
            moment (ISO 8601). Pair it with `updated_at_gteq` for a window. Example:
            2028-03-31T23:59:59.999Z.
        approved (bool | Unset): Set to true for leaves that were approved, false for leaves that
            were rejected. Leave it unset for every leave whatever its decision. Combining `approved:
            true` with `include_pending: true` returns approved and still-pending leaves together.
            Example: True.
        include_pending (bool | Unset): Set to true to include leaves still awaiting a decision.
            On its own it returns ONLY the pending ones; alongside `approved: true` it returns
            approved and pending together. Example: True.
        include_leave_type (bool | Unset): Retrieve leave types
        include_duration (bool | Unset): Retrieve leave duration Example: True.
        include_duration_by_day (bool | Unset): Retrieve the per-day breakdown of the leave's
            duration (`duration_by_day_attributes`)
        type_is_workable (bool | Unset): Set to true for leaves whose leave type counts as worked
            time, false for those that do not. Leave it unset to get both.
        type_is_payable (bool | Unset): Set to true for leaves whose leave type is paid, false for
            unpaid ones. Leave it unset to get both.
        forced_finish_on (str | Unset): Caps the per-day duration walk at this date. For endless
            leaves (`finish_on = nil`) it pins the walk end; for closed leaves whose `finish_on` sits
            past this date it truncates the walk. Never extends a leave past its real `finish_on`.
            Must fall inside the read window (from/to or overlaps_range_from/overlaps_range_to).
            Example: 2028-09-30.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | GetApi20270101ResourcesTimeoffLeavesResponse200]
    """

    kwargs = _get_kwargs(
        ids=ids,
        employee_ids=employee_ids,
        leave_type_id=leave_type_id,
        to=to,
        from_=from_,
        only_active=only_active,
        include_deleted_leaves=include_deleted_leaves,
        updated_at_gteq=updated_at_gteq,
        updated_at_lteq=updated_at_lteq,
        approved=approved,
        include_pending=include_pending,
        include_leave_type=include_leave_type,
        include_duration=include_duration,
        include_duration_by_day=include_duration_by_day,
        type_is_workable=type_is_workable,
        type_is_payable=type_is_payable,
        forced_finish_on=forced_finish_on,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    ids: list[str] | Unset = UNSET,
    employee_ids: list[str] | Unset = UNSET,
    leave_type_id: list[str] | Unset = UNSET,
    to: str | Unset = UNSET,
    from_: str | Unset = UNSET,
    only_active: bool | Unset = UNSET,
    include_deleted_leaves: bool,
    updated_at_gteq: str | Unset = UNSET,
    updated_at_lteq: str | Unset = UNSET,
    approved: bool | Unset = UNSET,
    include_pending: bool | Unset = UNSET,
    include_leave_type: bool | Unset = UNSET,
    include_duration: bool | Unset = UNSET,
    include_duration_by_day: bool | Unset = UNSET,
    type_is_workable: bool | Unset = UNSET,
    type_is_payable: bool | Unset = UNSET,
    forced_finish_on: str | Unset = UNSET,
) -> ErrorResponse | GetApi20270101ResourcesTimeoffLeavesResponse200 | None:
    """Reads all Leaves

     Reads all Leaves

    Args:
        ids (list[str] | Unset): Return only the leaves with these ids. Example: ['1'].
        employee_ids (list[str] | Unset): Return only the leaves of these employees. Example:
            ['1'].
        leave_type_id (list[str] | Unset): Return only the leaves of these leave types. Despite
            the singular name it takes a list. Example: ['36'].
        to (str | Unset): Return only the leaves that had already started by this date (start date
            on or before it). Usable on its own; pair it with `from` for a window. Example:
            2028-09-30.
        from_ (str | Unset): Return only the leaves that had not finished before this date,
            meaning they end on or after it or have no end date at all. Usable on its own; pair it
            with `to` for a window. Example: 2028-09-01.
        only_active (bool | Unset): Retrieve only active leaves
        include_deleted_leaves (bool): Whether to include deleted leaves (not included by default
            if not specified) Example: True.
        updated_at_gteq (str | Unset): Return only the leaves last modified at or after this
            moment (ISO 8601). Deleting a leave counts as a modification; deleted leaves are returned
            only together with `include_deleted_leaves`. Example: 2028-03-01T00:00:00.000Z.
        updated_at_lteq (str | Unset): Return only the leaves last modified at or before this
            moment (ISO 8601). Pair it with `updated_at_gteq` for a window. Example:
            2028-03-31T23:59:59.999Z.
        approved (bool | Unset): Set to true for leaves that were approved, false for leaves that
            were rejected. Leave it unset for every leave whatever its decision. Combining `approved:
            true` with `include_pending: true` returns approved and still-pending leaves together.
            Example: True.
        include_pending (bool | Unset): Set to true to include leaves still awaiting a decision.
            On its own it returns ONLY the pending ones; alongside `approved: true` it returns
            approved and pending together. Example: True.
        include_leave_type (bool | Unset): Retrieve leave types
        include_duration (bool | Unset): Retrieve leave duration Example: True.
        include_duration_by_day (bool | Unset): Retrieve the per-day breakdown of the leave's
            duration (`duration_by_day_attributes`)
        type_is_workable (bool | Unset): Set to true for leaves whose leave type counts as worked
            time, false for those that do not. Leave it unset to get both.
        type_is_payable (bool | Unset): Set to true for leaves whose leave type is paid, false for
            unpaid ones. Leave it unset to get both.
        forced_finish_on (str | Unset): Caps the per-day duration walk at this date. For endless
            leaves (`finish_on = nil`) it pins the walk end; for closed leaves whose `finish_on` sits
            past this date it truncates the walk. Never extends a leave past its real `finish_on`.
            Must fall inside the read window (from/to or overlaps_range_from/overlaps_range_to).
            Example: 2028-09-30.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | GetApi20270101ResourcesTimeoffLeavesResponse200
    """

    return (
        await asyncio_detailed(
            client=client,
            ids=ids,
            employee_ids=employee_ids,
            leave_type_id=leave_type_id,
            to=to,
            from_=from_,
            only_active=only_active,
            include_deleted_leaves=include_deleted_leaves,
            updated_at_gteq=updated_at_gteq,
            updated_at_lteq=updated_at_lteq,
            approved=approved,
            include_pending=include_pending,
            include_leave_type=include_leave_type,
            include_duration=include_duration,
            include_duration_by_day=include_duration_by_day,
            type_is_workable=type_is_workable,
            type_is_payable=type_is_payable,
            forced_finish_on=forced_finish_on,
        )
    ).parsed
