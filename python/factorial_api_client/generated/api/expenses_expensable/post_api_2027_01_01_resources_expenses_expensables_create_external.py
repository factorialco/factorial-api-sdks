from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.expenses_expensable import ExpensesExpensable
from ...models.post_api_20270101_resources_expenses_expensables_create_external_body import (
    PostApi20270101ResourcesExpensesExpensablesCreateExternalBody,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: PostApi20270101ResourcesExpensesExpensablesCreateExternalBody | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/2027-01-01/resources/expenses/expensables/create_external",
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | ExpensesExpensable | None:
    if response.status_code == 200:
        response_200 = ExpensesExpensable.from_dict(response.json())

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
) -> Response[ErrorResponse | ExpensesExpensable]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: PostApi20270101ResourcesExpensesExpensablesCreateExternalBody | Unset = UNSET,
) -> Response[ErrorResponse | ExpensesExpensable]:
    """Create an expense from external spend

     Create a regular expense on behalf of an employee, for integrations that bring spend from outside
    Factorial (travel agencies, fuel cards, meal vouchers, cards from other banks). The expense is
    created as a draft for the employee to complete and submit. Retrying with the same
    `external_reference` is refused with a 409 conflict whose message holds the id of the existing
    expense, so the integration can link to it instead of creating the expense twice. The employee is
    notified that a draft is waiting for them.

    Args:
        body (PostApi20270101ResourcesExpensesExpensablesCreateExternalBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | ExpensesExpensable]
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
    body: PostApi20270101ResourcesExpensesExpensablesCreateExternalBody | Unset = UNSET,
) -> ErrorResponse | ExpensesExpensable | None:
    """Create an expense from external spend

     Create a regular expense on behalf of an employee, for integrations that bring spend from outside
    Factorial (travel agencies, fuel cards, meal vouchers, cards from other banks). The expense is
    created as a draft for the employee to complete and submit. Retrying with the same
    `external_reference` is refused with a 409 conflict whose message holds the id of the existing
    expense, so the integration can link to it instead of creating the expense twice. The employee is
    notified that a draft is waiting for them.

    Args:
        body (PostApi20270101ResourcesExpensesExpensablesCreateExternalBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | ExpensesExpensable
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: PostApi20270101ResourcesExpensesExpensablesCreateExternalBody | Unset = UNSET,
) -> Response[ErrorResponse | ExpensesExpensable]:
    """Create an expense from external spend

     Create a regular expense on behalf of an employee, for integrations that bring spend from outside
    Factorial (travel agencies, fuel cards, meal vouchers, cards from other banks). The expense is
    created as a draft for the employee to complete and submit. Retrying with the same
    `external_reference` is refused with a 409 conflict whose message holds the id of the existing
    expense, so the integration can link to it instead of creating the expense twice. The employee is
    notified that a draft is waiting for them.

    Args:
        body (PostApi20270101ResourcesExpensesExpensablesCreateExternalBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | ExpensesExpensable]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: PostApi20270101ResourcesExpensesExpensablesCreateExternalBody | Unset = UNSET,
) -> ErrorResponse | ExpensesExpensable | None:
    """Create an expense from external spend

     Create a regular expense on behalf of an employee, for integrations that bring spend from outside
    Factorial (travel agencies, fuel cards, meal vouchers, cards from other banks). The expense is
    created as a draft for the employee to complete and submit. Retrying with the same
    `external_reference` is refused with a 409 conflict whose message holds the id of the existing
    expense, so the integration can link to it instead of creating the expense twice. The employee is
    notified that a draft is waiting for them.

    Args:
        body (PostApi20270101ResourcesExpensesExpensablesCreateExternalBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | ExpensesExpensable
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
