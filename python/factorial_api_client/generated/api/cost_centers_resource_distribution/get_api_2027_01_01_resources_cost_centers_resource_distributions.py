from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_api_20270101_resources_cost_centers_resource_distributions_response_200 import (
    GetApi20270101ResourcesCostCentersResourceDistributionsResponse200,
)
from ...types import UNSET, Response


def _get_kwargs(
    *,
    resource_type: str,
    resource_ids: list[str],
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["resource_type"] = resource_type

    json_resource_ids = resource_ids

    params["resource_ids[]"] = json_resource_ids

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/2027-01-01/resources/cost_centers/resource_distributions",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> GetApi20270101ResourcesCostCentersResourceDistributionsResponse200 | None:
    if response.status_code == 200:
        response_200 = GetApi20270101ResourcesCostCentersResourceDistributionsResponse200.from_dict(
            response.json()
        )

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[GetApi20270101ResourcesCostCentersResourceDistributionsResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    resource_type: str,
    resource_ids: list[str],
) -> Response[GetApi20270101ResourcesCostCentersResourceDistributionsResponse200]:
    """Reads all Resource distributions

     Reads all Resource distributions

    Args:
        resource_type (str): Type of the records to read the split of. Supported values:
            `expenses/expensable` (expenses, mileages and per diems) and `finance/financial_document`
            (financial documents, such as purchase invoices). Example: expenses/expensable.
        resource_ids (list[str]): IDs of the records to read the split of, at most 100 per
            request. For expenses, mileages and per diems, pass their `expenses_expensable_id`; for
            financial documents, their `id`. Example: ['1'].

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetApi20270101ResourcesCostCentersResourceDistributionsResponse200]
    """

    kwargs = _get_kwargs(
        resource_type=resource_type,
        resource_ids=resource_ids,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    resource_type: str,
    resource_ids: list[str],
) -> GetApi20270101ResourcesCostCentersResourceDistributionsResponse200 | None:
    """Reads all Resource distributions

     Reads all Resource distributions

    Args:
        resource_type (str): Type of the records to read the split of. Supported values:
            `expenses/expensable` (expenses, mileages and per diems) and `finance/financial_document`
            (financial documents, such as purchase invoices). Example: expenses/expensable.
        resource_ids (list[str]): IDs of the records to read the split of, at most 100 per
            request. For expenses, mileages and per diems, pass their `expenses_expensable_id`; for
            financial documents, their `id`. Example: ['1'].

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetApi20270101ResourcesCostCentersResourceDistributionsResponse200
    """

    return sync_detailed(
        client=client,
        resource_type=resource_type,
        resource_ids=resource_ids,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    resource_type: str,
    resource_ids: list[str],
) -> Response[GetApi20270101ResourcesCostCentersResourceDistributionsResponse200]:
    """Reads all Resource distributions

     Reads all Resource distributions

    Args:
        resource_type (str): Type of the records to read the split of. Supported values:
            `expenses/expensable` (expenses, mileages and per diems) and `finance/financial_document`
            (financial documents, such as purchase invoices). Example: expenses/expensable.
        resource_ids (list[str]): IDs of the records to read the split of, at most 100 per
            request. For expenses, mileages and per diems, pass their `expenses_expensable_id`; for
            financial documents, their `id`. Example: ['1'].

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetApi20270101ResourcesCostCentersResourceDistributionsResponse200]
    """

    kwargs = _get_kwargs(
        resource_type=resource_type,
        resource_ids=resource_ids,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    resource_type: str,
    resource_ids: list[str],
) -> GetApi20270101ResourcesCostCentersResourceDistributionsResponse200 | None:
    """Reads all Resource distributions

     Reads all Resource distributions

    Args:
        resource_type (str): Type of the records to read the split of. Supported values:
            `expenses/expensable` (expenses, mileages and per diems) and `finance/financial_document`
            (financial documents, such as purchase invoices). Example: expenses/expensable.
        resource_ids (list[str]): IDs of the records to read the split of, at most 100 per
            request. For expenses, mileages and per diems, pass their `expenses_expensable_id`; for
            financial documents, their `id`. Example: ['1'].

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetApi20270101ResourcesCostCentersResourceDistributionsResponse200
    """

    return (
        await asyncio_detailed(
            client=client,
            resource_type=resource_type,
            resource_ids=resource_ids,
        )
    ).parsed
