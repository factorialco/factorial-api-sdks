from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.contracts_contract import ContractsContract
from ...models.post_api_20270101_resources_contracts_contracts_end_activity_period_body import (
    PostApi20270101ResourcesContractsContractsEndActivityPeriodBody,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: PostApi20270101ResourcesContractsContractsEndActivityPeriodBody | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/2027-01-01/resources/contracts/contracts/end_activity_period",
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ContractsContract | None:
    if response.status_code == 200:
        response_200 = ContractsContract.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ContractsContract]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: PostApi20270101ResourcesContractsContractsEndActivityPeriodBody | Unset = UNSET,
) -> Response[ContractsContract]:
    r"""End the activity period of a permanent seasonal contract.

     Ends the current activity period of a permanent seasonal contract, the same as \"End activity
    period\" in Factorial. The employee is terminated for inactivity, on the last day of the period
    unless employee_terminated_on gives a date up to 7 days later. An employee who still has an active
    contract on another employment stays active, and employee_terminated_on and reassign_to_employee_id
    are then not used. The contract must have an activity period in force today. To import past periods,
    use add_activity_period.

    Args:
        body (PostApi20270101ResourcesContractsContractsEndActivityPeriodBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ContractsContract]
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
    body: PostApi20270101ResourcesContractsContractsEndActivityPeriodBody | Unset = UNSET,
) -> ContractsContract | None:
    r"""End the activity period of a permanent seasonal contract.

     Ends the current activity period of a permanent seasonal contract, the same as \"End activity
    period\" in Factorial. The employee is terminated for inactivity, on the last day of the period
    unless employee_terminated_on gives a date up to 7 days later. An employee who still has an active
    contract on another employment stays active, and employee_terminated_on and reassign_to_employee_id
    are then not used. The contract must have an activity period in force today. To import past periods,
    use add_activity_period.

    Args:
        body (PostApi20270101ResourcesContractsContractsEndActivityPeriodBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ContractsContract
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: PostApi20270101ResourcesContractsContractsEndActivityPeriodBody | Unset = UNSET,
) -> Response[ContractsContract]:
    r"""End the activity period of a permanent seasonal contract.

     Ends the current activity period of a permanent seasonal contract, the same as \"End activity
    period\" in Factorial. The employee is terminated for inactivity, on the last day of the period
    unless employee_terminated_on gives a date up to 7 days later. An employee who still has an active
    contract on another employment stays active, and employee_terminated_on and reassign_to_employee_id
    are then not used. The contract must have an activity period in force today. To import past periods,
    use add_activity_period.

    Args:
        body (PostApi20270101ResourcesContractsContractsEndActivityPeriodBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ContractsContract]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: PostApi20270101ResourcesContractsContractsEndActivityPeriodBody | Unset = UNSET,
) -> ContractsContract | None:
    r"""End the activity period of a permanent seasonal contract.

     Ends the current activity period of a permanent seasonal contract, the same as \"End activity
    period\" in Factorial. The employee is terminated for inactivity, on the last day of the period
    unless employee_terminated_on gives a date up to 7 days later. An employee who still has an active
    contract on another employment stays active, and employee_terminated_on and reassign_to_employee_id
    are then not used. The contract must have an activity period in force today. To import past periods,
    use add_activity_period.

    Args:
        body (PostApi20270101ResourcesContractsContractsEndActivityPeriodBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ContractsContract
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
