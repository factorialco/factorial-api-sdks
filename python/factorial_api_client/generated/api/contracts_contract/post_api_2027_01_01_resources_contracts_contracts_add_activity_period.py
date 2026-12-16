from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.contracts_contract import ContractsContract
from ...models.error_response import ErrorResponse
from ...models.post_api_20270101_resources_contracts_contracts_add_activity_period_body import (
    PostApi20270101ResourcesContractsContractsAddActivityPeriodBody,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: PostApi20270101ResourcesContractsContractsAddActivityPeriodBody | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/2027-01-01/resources/contracts/contracts/add_activity_period",
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ContractsContract | ErrorResponse | None:
    if response.status_code == 200:
        response_200 = ContractsContract.from_dict(response.json())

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
) -> Response[ContractsContract | ErrorResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: PostApi20270101ResourcesContractsContractsAddActivityPeriodBody | Unset = UNSET,
) -> Response[ContractsContract | ErrorResponse]:
    """Add an activity period to a permanent seasonal contract.

     Adds an activity period, with any start and end dates, to an existing permanent seasonal contract.
    Use it to import the history of the contract. The period takes the contract conditions in force on
    its start date. It must start on or after the contract start date, leave at least one day of
    inactivity before and after any other activity period, and end before the employee's next contract
    starts and before the contract end date, when it has one. Only the latest period can be left open.
    Adding a period neither terminates nor reactivates the employee, nor discards a pending termination
    task.

    Args:
        body (PostApi20270101ResourcesContractsContractsAddActivityPeriodBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ContractsContract | ErrorResponse]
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
    body: PostApi20270101ResourcesContractsContractsAddActivityPeriodBody | Unset = UNSET,
) -> ContractsContract | ErrorResponse | None:
    """Add an activity period to a permanent seasonal contract.

     Adds an activity period, with any start and end dates, to an existing permanent seasonal contract.
    Use it to import the history of the contract. The period takes the contract conditions in force on
    its start date. It must start on or after the contract start date, leave at least one day of
    inactivity before and after any other activity period, and end before the employee's next contract
    starts and before the contract end date, when it has one. Only the latest period can be left open.
    Adding a period neither terminates nor reactivates the employee, nor discards a pending termination
    task.

    Args:
        body (PostApi20270101ResourcesContractsContractsAddActivityPeriodBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ContractsContract | ErrorResponse
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: PostApi20270101ResourcesContractsContractsAddActivityPeriodBody | Unset = UNSET,
) -> Response[ContractsContract | ErrorResponse]:
    """Add an activity period to a permanent seasonal contract.

     Adds an activity period, with any start and end dates, to an existing permanent seasonal contract.
    Use it to import the history of the contract. The period takes the contract conditions in force on
    its start date. It must start on or after the contract start date, leave at least one day of
    inactivity before and after any other activity period, and end before the employee's next contract
    starts and before the contract end date, when it has one. Only the latest period can be left open.
    Adding a period neither terminates nor reactivates the employee, nor discards a pending termination
    task.

    Args:
        body (PostApi20270101ResourcesContractsContractsAddActivityPeriodBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ContractsContract | ErrorResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: PostApi20270101ResourcesContractsContractsAddActivityPeriodBody | Unset = UNSET,
) -> ContractsContract | ErrorResponse | None:
    """Add an activity period to a permanent seasonal contract.

     Adds an activity period, with any start and end dates, to an existing permanent seasonal contract.
    Use it to import the history of the contract. The period takes the contract conditions in force on
    its start date. It must start on or after the contract start date, leave at least one day of
    inactivity before and after any other activity period, and end before the employee's next contract
    starts and before the contract end date, when it has one. Only the latest period can be left open.
    Adding a period neither terminates nor reactivates the employee, nor discards a pending termination
    task.

    Args:
        body (PostApi20270101ResourcesContractsContractsAddActivityPeriodBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ContractsContract | ErrorResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
