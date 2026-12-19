from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.get_api_20270101_resources_finance_tax_codes_response_200 import (
    GetApi20270101ResourcesFinanceTaxCodesResponse200,
)
from ...models.get_api_20270101_resources_finance_tax_codes_source import (
    GetApi20270101ResourcesFinanceTaxCodesSource,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    ids: list[str] | Unset = UNSET,
    tax_type_ids: list[str] | Unset = UNSET,
    active: bool | Unset = UNSET,
    source: GetApi20270101ResourcesFinanceTaxCodesSource | Unset = UNSET,
    updated_from: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_ids: list[str] | Unset = UNSET
    if not isinstance(ids, Unset):
        json_ids = ids

    params["ids[]"] = json_ids

    json_tax_type_ids: list[str] | Unset = UNSET
    if not isinstance(tax_type_ids, Unset):
        json_tax_type_ids = tax_type_ids

    params["tax_type_ids[]"] = json_tax_type_ids

    params["active"] = active

    json_source: str | Unset = UNSET
    if not isinstance(source, Unset):
        json_source = source.value

    params["source"] = json_source

    params["updated_from"] = updated_from

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/2027-01-01/resources/finance/tax_codes",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | GetApi20270101ResourcesFinanceTaxCodesResponse200 | None:
    if response.status_code == 200:
        response_200 = GetApi20270101ResourcesFinanceTaxCodesResponse200.from_dict(response.json())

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
) -> Response[ErrorResponse | GetApi20270101ResourcesFinanceTaxCodesResponse200]:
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
    tax_type_ids: list[str] | Unset = UNSET,
    active: bool | Unset = UNSET,
    source: GetApi20270101ResourcesFinanceTaxCodesSource | Unset = UNSET,
    updated_from: str | Unset = UNSET,
) -> Response[ErrorResponse | GetApi20270101ResourcesFinanceTaxCodesResponse200]:
    """Reads all Tax codes

     Reads all Tax codes

    Args:
        ids (list[str] | Unset): List of TaxCode IDs to filter. Example: ['123'].
        tax_type_ids (list[str] | Unset): List of TaxType IDs to filter TaxCode records. Example:
            ['1234'].
        active (bool | Unset): Filters TaxCode records by their active state. Example: True.
        source (GetApi20270101ResourcesFinanceTaxCodesSource | Unset): Filters TaxCode records by
            their source (custom, integration). Example: custom.
        updated_from (str | Unset): Start date for filtering TaxCode records based on their last
            update. Example: 2025-01-01.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | GetApi20270101ResourcesFinanceTaxCodesResponse200]
    """

    kwargs = _get_kwargs(
        ids=ids,
        tax_type_ids=tax_type_ids,
        active=active,
        source=source,
        updated_from=updated_from,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    ids: list[str] | Unset = UNSET,
    tax_type_ids: list[str] | Unset = UNSET,
    active: bool | Unset = UNSET,
    source: GetApi20270101ResourcesFinanceTaxCodesSource | Unset = UNSET,
    updated_from: str | Unset = UNSET,
) -> ErrorResponse | GetApi20270101ResourcesFinanceTaxCodesResponse200 | None:
    """Reads all Tax codes

     Reads all Tax codes

    Args:
        ids (list[str] | Unset): List of TaxCode IDs to filter. Example: ['123'].
        tax_type_ids (list[str] | Unset): List of TaxType IDs to filter TaxCode records. Example:
            ['1234'].
        active (bool | Unset): Filters TaxCode records by their active state. Example: True.
        source (GetApi20270101ResourcesFinanceTaxCodesSource | Unset): Filters TaxCode records by
            their source (custom, integration). Example: custom.
        updated_from (str | Unset): Start date for filtering TaxCode records based on their last
            update. Example: 2025-01-01.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | GetApi20270101ResourcesFinanceTaxCodesResponse200
    """

    return sync_detailed(
        client=client,
        ids=ids,
        tax_type_ids=tax_type_ids,
        active=active,
        source=source,
        updated_from=updated_from,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    ids: list[str] | Unset = UNSET,
    tax_type_ids: list[str] | Unset = UNSET,
    active: bool | Unset = UNSET,
    source: GetApi20270101ResourcesFinanceTaxCodesSource | Unset = UNSET,
    updated_from: str | Unset = UNSET,
) -> Response[ErrorResponse | GetApi20270101ResourcesFinanceTaxCodesResponse200]:
    """Reads all Tax codes

     Reads all Tax codes

    Args:
        ids (list[str] | Unset): List of TaxCode IDs to filter. Example: ['123'].
        tax_type_ids (list[str] | Unset): List of TaxType IDs to filter TaxCode records. Example:
            ['1234'].
        active (bool | Unset): Filters TaxCode records by their active state. Example: True.
        source (GetApi20270101ResourcesFinanceTaxCodesSource | Unset): Filters TaxCode records by
            their source (custom, integration). Example: custom.
        updated_from (str | Unset): Start date for filtering TaxCode records based on their last
            update. Example: 2025-01-01.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | GetApi20270101ResourcesFinanceTaxCodesResponse200]
    """

    kwargs = _get_kwargs(
        ids=ids,
        tax_type_ids=tax_type_ids,
        active=active,
        source=source,
        updated_from=updated_from,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    ids: list[str] | Unset = UNSET,
    tax_type_ids: list[str] | Unset = UNSET,
    active: bool | Unset = UNSET,
    source: GetApi20270101ResourcesFinanceTaxCodesSource | Unset = UNSET,
    updated_from: str | Unset = UNSET,
) -> ErrorResponse | GetApi20270101ResourcesFinanceTaxCodesResponse200 | None:
    """Reads all Tax codes

     Reads all Tax codes

    Args:
        ids (list[str] | Unset): List of TaxCode IDs to filter. Example: ['123'].
        tax_type_ids (list[str] | Unset): List of TaxType IDs to filter TaxCode records. Example:
            ['1234'].
        active (bool | Unset): Filters TaxCode records by their active state. Example: True.
        source (GetApi20270101ResourcesFinanceTaxCodesSource | Unset): Filters TaxCode records by
            their source (custom, integration). Example: custom.
        updated_from (str | Unset): Start date for filtering TaxCode records based on their last
            update. Example: 2025-01-01.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | GetApi20270101ResourcesFinanceTaxCodesResponse200
    """

    return (
        await asyncio_detailed(
            client=client,
            ids=ids,
            tax_type_ids=tax_type_ids,
            active=active,
            source=source,
            updated_from=updated_from,
        )
    ).parsed
