from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.get_api_20270101_resources_attendance_extra_hours_settlements_response_200 import (
    GetApi20270101ResourcesAttendanceExtraHoursSettlementsResponse200,
)
from ...types import UNSET, Response


def _get_kwargs(
    *,
    employee_ids: list[str],
    start_on: str,
    end_on: str,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_employee_ids = employee_ids

    params["employee_ids[]"] = json_employee_ids

    params["start_on"] = start_on

    params["end_on"] = end_on

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/2027-01-01/resources/attendance/extra_hours_settlements",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | GetApi20270101ResourcesAttendanceExtraHoursSettlementsResponse200 | None:
    if response.status_code == 200:
        response_200 = GetApi20270101ResourcesAttendanceExtraHoursSettlementsResponse200.from_dict(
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
) -> Response[ErrorResponse | GetApi20270101ResourcesAttendanceExtraHoursSettlementsResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    employee_ids: list[str],
    start_on: str,
    end_on: str,
) -> Response[ErrorResponse | GetApi20270101ResourcesAttendanceExtraHoursSettlementsResponse200]:
    """Reads the extra hours each rule settled

     Lists, per employee, the minutes each extra hours rule settled on the last day of every overtime
    period that closes between start_on and end_on. A period that is still open has no settlement yet.
    The minutes come from the same balance the timesheet shows. Rules that pay through payroll, credit
    the bank of hours or credit time off are all listed, with their destination. Bank of hours minutes
    are left out for employees whose bank of hours the caller can't see. Minutes later paid through
    Compensate are not subtracted, so an integration that also exports compensations can pay them twice.
    Reads at most 100 employees and 62 days at a time, in one response.

    Args:
        employee_ids (list[str]): Employees to read, at most 100. Employees that can't be read are
            left out. Example: ['1'].
        start_on (str): First day to read. Settlements are dated on the last day of their period.
            Example: 2026-11-01.
        end_on (str): Last day to read, at most 61 days after start_on. Example: 2026-11-30.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | GetApi20270101ResourcesAttendanceExtraHoursSettlementsResponse200]
    """

    kwargs = _get_kwargs(
        employee_ids=employee_ids,
        start_on=start_on,
        end_on=end_on,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    employee_ids: list[str],
    start_on: str,
    end_on: str,
) -> ErrorResponse | GetApi20270101ResourcesAttendanceExtraHoursSettlementsResponse200 | None:
    """Reads the extra hours each rule settled

     Lists, per employee, the minutes each extra hours rule settled on the last day of every overtime
    period that closes between start_on and end_on. A period that is still open has no settlement yet.
    The minutes come from the same balance the timesheet shows. Rules that pay through payroll, credit
    the bank of hours or credit time off are all listed, with their destination. Bank of hours minutes
    are left out for employees whose bank of hours the caller can't see. Minutes later paid through
    Compensate are not subtracted, so an integration that also exports compensations can pay them twice.
    Reads at most 100 employees and 62 days at a time, in one response.

    Args:
        employee_ids (list[str]): Employees to read, at most 100. Employees that can't be read are
            left out. Example: ['1'].
        start_on (str): First day to read. Settlements are dated on the last day of their period.
            Example: 2026-11-01.
        end_on (str): Last day to read, at most 61 days after start_on. Example: 2026-11-30.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | GetApi20270101ResourcesAttendanceExtraHoursSettlementsResponse200
    """

    return sync_detailed(
        client=client,
        employee_ids=employee_ids,
        start_on=start_on,
        end_on=end_on,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    employee_ids: list[str],
    start_on: str,
    end_on: str,
) -> Response[ErrorResponse | GetApi20270101ResourcesAttendanceExtraHoursSettlementsResponse200]:
    """Reads the extra hours each rule settled

     Lists, per employee, the minutes each extra hours rule settled on the last day of every overtime
    period that closes between start_on and end_on. A period that is still open has no settlement yet.
    The minutes come from the same balance the timesheet shows. Rules that pay through payroll, credit
    the bank of hours or credit time off are all listed, with their destination. Bank of hours minutes
    are left out for employees whose bank of hours the caller can't see. Minutes later paid through
    Compensate are not subtracted, so an integration that also exports compensations can pay them twice.
    Reads at most 100 employees and 62 days at a time, in one response.

    Args:
        employee_ids (list[str]): Employees to read, at most 100. Employees that can't be read are
            left out. Example: ['1'].
        start_on (str): First day to read. Settlements are dated on the last day of their period.
            Example: 2026-11-01.
        end_on (str): Last day to read, at most 61 days after start_on. Example: 2026-11-30.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | GetApi20270101ResourcesAttendanceExtraHoursSettlementsResponse200]
    """

    kwargs = _get_kwargs(
        employee_ids=employee_ids,
        start_on=start_on,
        end_on=end_on,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    employee_ids: list[str],
    start_on: str,
    end_on: str,
) -> ErrorResponse | GetApi20270101ResourcesAttendanceExtraHoursSettlementsResponse200 | None:
    """Reads the extra hours each rule settled

     Lists, per employee, the minutes each extra hours rule settled on the last day of every overtime
    period that closes between start_on and end_on. A period that is still open has no settlement yet.
    The minutes come from the same balance the timesheet shows. Rules that pay through payroll, credit
    the bank of hours or credit time off are all listed, with their destination. Bank of hours minutes
    are left out for employees whose bank of hours the caller can't see. Minutes later paid through
    Compensate are not subtracted, so an integration that also exports compensations can pay them twice.
    Reads at most 100 employees and 62 days at a time, in one response.

    Args:
        employee_ids (list[str]): Employees to read, at most 100. Employees that can't be read are
            left out. Example: ['1'].
        start_on (str): First day to read. Settlements are dated on the last day of their period.
            Example: 2026-11-01.
        end_on (str): Last day to read, at most 61 days after start_on. Example: 2026-11-30.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | GetApi20270101ResourcesAttendanceExtraHoursSettlementsResponse200
    """

    return (
        await asyncio_detailed(
            client=client,
            employee_ids=employee_ids,
            start_on=start_on,
            end_on=end_on,
        )
    ).parsed
