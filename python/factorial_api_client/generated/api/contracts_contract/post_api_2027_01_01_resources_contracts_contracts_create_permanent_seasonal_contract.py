from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.contracts_contract import ContractsContract
from ...models.error_response import ErrorResponse
from ...models.post_api_20270101_resources_contracts_contracts_create_permanent_seasonal_contract_body import (
    PostApi20270101ResourcesContractsContractsCreatePermanentSeasonalContractBody,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: PostApi20270101ResourcesContractsContractsCreatePermanentSeasonalContractBody
    | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/2027-01-01/resources/contracts/contracts/create_permanent_seasonal_contract",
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
    body: PostApi20270101ResourcesContractsContractsCreatePermanentSeasonalContractBody
    | Unset = UNSET,
) -> Response[ContractsContract | ErrorResponse]:
    """Create a permanent seasonal contract.

     Creates a permanent seasonal (fijo discontinuo) contract for an employee, together with its first
    activity period. The contract type is set to permanent seasonal when it is available for the legal
    entity, so it does not need to be sent in country_data_inputs, and any other contract type is
    refused. When it is not available, for example because the legal entity's contract template is not
    ready yet, the contract is created without a contract type. Only available to companies with
    permanent seasonal contracts enabled, for employees under a Spanish legal entity. Closing the first
    activity period through first_activity_period_ends_on leaves the contract inactive from the next day
    but does not terminate the employee, nor discard a pending termination task. Fails if the employee
    already has a contract starting on starts_on, or a contract still ongoing on that date. When the
    employee has a later contract, the first activity period must end before it starts.

    Args:
        body (PostApi20270101ResourcesContractsContractsCreatePermanentSeasonalContractBody |
            Unset):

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
    body: PostApi20270101ResourcesContractsContractsCreatePermanentSeasonalContractBody
    | Unset = UNSET,
) -> ContractsContract | ErrorResponse | None:
    """Create a permanent seasonal contract.

     Creates a permanent seasonal (fijo discontinuo) contract for an employee, together with its first
    activity period. The contract type is set to permanent seasonal when it is available for the legal
    entity, so it does not need to be sent in country_data_inputs, and any other contract type is
    refused. When it is not available, for example because the legal entity's contract template is not
    ready yet, the contract is created without a contract type. Only available to companies with
    permanent seasonal contracts enabled, for employees under a Spanish legal entity. Closing the first
    activity period through first_activity_period_ends_on leaves the contract inactive from the next day
    but does not terminate the employee, nor discard a pending termination task. Fails if the employee
    already has a contract starting on starts_on, or a contract still ongoing on that date. When the
    employee has a later contract, the first activity period must end before it starts.

    Args:
        body (PostApi20270101ResourcesContractsContractsCreatePermanentSeasonalContractBody |
            Unset):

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
    body: PostApi20270101ResourcesContractsContractsCreatePermanentSeasonalContractBody
    | Unset = UNSET,
) -> Response[ContractsContract | ErrorResponse]:
    """Create a permanent seasonal contract.

     Creates a permanent seasonal (fijo discontinuo) contract for an employee, together with its first
    activity period. The contract type is set to permanent seasonal when it is available for the legal
    entity, so it does not need to be sent in country_data_inputs, and any other contract type is
    refused. When it is not available, for example because the legal entity's contract template is not
    ready yet, the contract is created without a contract type. Only available to companies with
    permanent seasonal contracts enabled, for employees under a Spanish legal entity. Closing the first
    activity period through first_activity_period_ends_on leaves the contract inactive from the next day
    but does not terminate the employee, nor discard a pending termination task. Fails if the employee
    already has a contract starting on starts_on, or a contract still ongoing on that date. When the
    employee has a later contract, the first activity period must end before it starts.

    Args:
        body (PostApi20270101ResourcesContractsContractsCreatePermanentSeasonalContractBody |
            Unset):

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
    body: PostApi20270101ResourcesContractsContractsCreatePermanentSeasonalContractBody
    | Unset = UNSET,
) -> ContractsContract | ErrorResponse | None:
    """Create a permanent seasonal contract.

     Creates a permanent seasonal (fijo discontinuo) contract for an employee, together with its first
    activity period. The contract type is set to permanent seasonal when it is available for the legal
    entity, so it does not need to be sent in country_data_inputs, and any other contract type is
    refused. When it is not available, for example because the legal entity's contract template is not
    ready yet, the contract is created without a contract type. Only available to companies with
    permanent seasonal contracts enabled, for employees under a Spanish legal entity. Closing the first
    activity period through first_activity_period_ends_on leaves the contract inactive from the next day
    but does not terminate the employee, nor discard a pending termination task. Fails if the employee
    already has a contract starting on starts_on, or a contract still ongoing on that date. When the
    employee has a later contract, the first activity period must end before it starts.

    Args:
        body (PostApi20270101ResourcesContractsContractsCreatePermanentSeasonalContractBody |
            Unset):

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
