from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.get_api_20270101_resources_attendance_shift_version_histories_response_200 import (
    GetApi20270101ResourcesAttendanceShiftVersionHistoriesResponse200,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    shift_ids: list[str],
    start_on: str | Unset = UNSET,
    end_on: str | Unset = UNSET,
    employee_id: str,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_shift_ids = shift_ids

    params["shift_ids[]"] = json_shift_ids

    params["start_on"] = start_on

    params["end_on"] = end_on

    params["employee_id"] = employee_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/2027-01-01/resources/attendance/shift_version_histories",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | GetApi20270101ResourcesAttendanceShiftVersionHistoriesResponse200 | None:
    if response.status_code == 200:
        response_200 = GetApi20270101ResourcesAttendanceShiftVersionHistoriesResponse200.from_dict(
            response.json()
        )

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
) -> Response[ErrorResponse | GetApi20270101ResourcesAttendanceShiftVersionHistoriesResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    shift_ids: list[str],
    start_on: str | Unset = UNSET,
    end_on: str | Unset = UNSET,
    employee_id: str,
) -> Response[ErrorResponse | GetApi20270101ResourcesAttendanceShiftVersionHistoriesResponse200]:
    """Reads the version history of shifts

     Lists the changes recorded on the given shifts of an employee, oldest first. Only existing shifts
    have a history; a deleted shift's history can't be read. A request returns at most 500 changes, or
    20 per requested shift when that is more, and never more than 5,000. When a history is longer, its
    newest changes are left out, so request a few shifts at a time.

    Args:
        shift_ids (list[str]): Ids of the shifts whose history is returned. Ids of shifts that
            don't exist or can't be read are left out; the rest still return. Example: ['1', '2'].
        start_on (str | Unset): Return only the shifts whose reference date is on or after this
            date. Example: 2026-01-01.
        end_on (str | Unset): Return only the shifts whose reference date is on or before this
            date. Example: 2026-01-31.
        employee_id (str): Id of the employee the shifts belong to. Shifts of other employees are
            left out. Example: 1.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | GetApi20270101ResourcesAttendanceShiftVersionHistoriesResponse200]
    """

    kwargs = _get_kwargs(
        shift_ids=shift_ids,
        start_on=start_on,
        end_on=end_on,
        employee_id=employee_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    shift_ids: list[str],
    start_on: str | Unset = UNSET,
    end_on: str | Unset = UNSET,
    employee_id: str,
) -> ErrorResponse | GetApi20270101ResourcesAttendanceShiftVersionHistoriesResponse200 | None:
    """Reads the version history of shifts

     Lists the changes recorded on the given shifts of an employee, oldest first. Only existing shifts
    have a history; a deleted shift's history can't be read. A request returns at most 500 changes, or
    20 per requested shift when that is more, and never more than 5,000. When a history is longer, its
    newest changes are left out, so request a few shifts at a time.

    Args:
        shift_ids (list[str]): Ids of the shifts whose history is returned. Ids of shifts that
            don't exist or can't be read are left out; the rest still return. Example: ['1', '2'].
        start_on (str | Unset): Return only the shifts whose reference date is on or after this
            date. Example: 2026-01-01.
        end_on (str | Unset): Return only the shifts whose reference date is on or before this
            date. Example: 2026-01-31.
        employee_id (str): Id of the employee the shifts belong to. Shifts of other employees are
            left out. Example: 1.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | GetApi20270101ResourcesAttendanceShiftVersionHistoriesResponse200
    """

    return sync_detailed(
        client=client,
        shift_ids=shift_ids,
        start_on=start_on,
        end_on=end_on,
        employee_id=employee_id,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    shift_ids: list[str],
    start_on: str | Unset = UNSET,
    end_on: str | Unset = UNSET,
    employee_id: str,
) -> Response[ErrorResponse | GetApi20270101ResourcesAttendanceShiftVersionHistoriesResponse200]:
    """Reads the version history of shifts

     Lists the changes recorded on the given shifts of an employee, oldest first. Only existing shifts
    have a history; a deleted shift's history can't be read. A request returns at most 500 changes, or
    20 per requested shift when that is more, and never more than 5,000. When a history is longer, its
    newest changes are left out, so request a few shifts at a time.

    Args:
        shift_ids (list[str]): Ids of the shifts whose history is returned. Ids of shifts that
            don't exist or can't be read are left out; the rest still return. Example: ['1', '2'].
        start_on (str | Unset): Return only the shifts whose reference date is on or after this
            date. Example: 2026-01-01.
        end_on (str | Unset): Return only the shifts whose reference date is on or before this
            date. Example: 2026-01-31.
        employee_id (str): Id of the employee the shifts belong to. Shifts of other employees are
            left out. Example: 1.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | GetApi20270101ResourcesAttendanceShiftVersionHistoriesResponse200]
    """

    kwargs = _get_kwargs(
        shift_ids=shift_ids,
        start_on=start_on,
        end_on=end_on,
        employee_id=employee_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    shift_ids: list[str],
    start_on: str | Unset = UNSET,
    end_on: str | Unset = UNSET,
    employee_id: str,
) -> ErrorResponse | GetApi20270101ResourcesAttendanceShiftVersionHistoriesResponse200 | None:
    """Reads the version history of shifts

     Lists the changes recorded on the given shifts of an employee, oldest first. Only existing shifts
    have a history; a deleted shift's history can't be read. A request returns at most 500 changes, or
    20 per requested shift when that is more, and never more than 5,000. When a history is longer, its
    newest changes are left out, so request a few shifts at a time.

    Args:
        shift_ids (list[str]): Ids of the shifts whose history is returned. Ids of shifts that
            don't exist or can't be read are left out; the rest still return. Example: ['1', '2'].
        start_on (str | Unset): Return only the shifts whose reference date is on or after this
            date. Example: 2026-01-01.
        end_on (str | Unset): Return only the shifts whose reference date is on or before this
            date. Example: 2026-01-31.
        employee_id (str): Id of the employee the shifts belong to. Shifts of other employees are
            left out. Example: 1.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | GetApi20270101ResourcesAttendanceShiftVersionHistoriesResponse200
    """

    return (
        await asyncio_detailed(
            client=client,
            shift_ids=shift_ids,
            start_on=start_on,
            end_on=end_on,
            employee_id=employee_id,
        )
    ).parsed
