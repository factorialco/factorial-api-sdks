from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.get_api_20270101_resources_finance_contacts_contact_type import (
    GetApi20270101ResourcesFinanceContactsContactType,
)
from ...models.get_api_20270101_resources_finance_contacts_response_200 import (
    GetApi20270101ResourcesFinanceContactsResponse200,
)
from ...models.get_api_20270101_resources_finance_contacts_statuses import (
    GetApi20270101ResourcesFinanceContactsStatuses,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    ids: list[str] | Unset = UNSET,
    tax_ids: list[str] | Unset = UNSET,
    tax_id_country_code: str | Unset = UNSET,
    legal_name: str | Unset = UNSET,
    name: str | Unset = UNSET,
    contact_type: GetApi20270101ResourcesFinanceContactsContactType | Unset = UNSET,
    website: str | Unset = UNSET,
    email: str | Unset = UNSET,
    phone_number: str | Unset = UNSET,
    updated_from: str | Unset = UNSET,
    statuses: GetApi20270101ResourcesFinanceContactsStatuses | Unset = UNSET,
    exclude_archived: bool | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_ids: list[str] | Unset = UNSET
    if not isinstance(ids, Unset):
        json_ids = ids

    params["ids[]"] = json_ids

    json_tax_ids: list[str] | Unset = UNSET
    if not isinstance(tax_ids, Unset):
        json_tax_ids = tax_ids

    params["tax_ids[]"] = json_tax_ids

    params["tax_id_country_code"] = tax_id_country_code

    params["legal_name"] = legal_name

    params["name"] = name

    json_contact_type: str | Unset = UNSET
    if not isinstance(contact_type, Unset):
        json_contact_type = contact_type.value

    params["contact_type"] = json_contact_type

    params["website"] = website

    params["email"] = email

    params["phone_number"] = phone_number

    params["updated_from"] = updated_from

    json_statuses: str | Unset = UNSET
    if not isinstance(statuses, Unset):
        json_statuses = statuses.value

    params["statuses[]"] = json_statuses

    params["exclude_archived"] = exclude_archived

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/2027-01-01/resources/finance/contacts",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | GetApi20270101ResourcesFinanceContactsResponse200 | None:
    if response.status_code == 200:
        response_200 = GetApi20270101ResourcesFinanceContactsResponse200.from_dict(response.json())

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
) -> Response[ErrorResponse | GetApi20270101ResourcesFinanceContactsResponse200]:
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
    tax_ids: list[str] | Unset = UNSET,
    tax_id_country_code: str | Unset = UNSET,
    legal_name: str | Unset = UNSET,
    name: str | Unset = UNSET,
    contact_type: GetApi20270101ResourcesFinanceContactsContactType | Unset = UNSET,
    website: str | Unset = UNSET,
    email: str | Unset = UNSET,
    phone_number: str | Unset = UNSET,
    updated_from: str | Unset = UNSET,
    statuses: GetApi20270101ResourcesFinanceContactsStatuses | Unset = UNSET,
    exclude_archived: bool | Unset = UNSET,
) -> Response[ErrorResponse | GetApi20270101ResourcesFinanceContactsResponse200]:
    """Reads all Contacts

     Reads all Contacts

    Args:
        ids (list[str] | Unset): List of Contact IDs to filter by. Example: ['123', '456'].
        tax_ids (list[str] | Unset): List of Tax IDs to filter by. Example: ['X1234567',
            'B7654321'].
        tax_id_country_code (str | Unset): ISO 3166-1 alpha-2 code of the country the tax_ids
            belong to. The tax_ids filter also matches the same tax ID written with other spacing,
            punctuation or a leading label such as CIF or VAT, and with or without a VAT country
            prefix. A tax ID without a prefix then only matches contacts stored with this country's
            prefix; without this field, with any prefix. A tax ID with a prefix matches contacts
            stored without it only when they are from that country or have no country. Tax IDs need
            five digits, or eight characters with a digit, to match this way; any other only matches
            contacts that store exactly the same value. Example: ES.
        legal_name (str | Unset): Filter by partial match of a contact's legal name. Example:
            Google.
        name (str | Unset): The commercial name of the Contact. Example: Google.
        contact_type (GetApi20270101ResourcesFinanceContactsContactType | Unset): Type of the
            contact (defaults to Vendor). Example: vendor.
        website (str | Unset): The website of the Contact. Example: https://www.example.com.
        email (str | Unset): The email of the Contact. Example: contact@example.com.
        phone_number (str | Unset): The phone number of the Contact. Example: +1234567890.
        updated_from (str | Unset): Start date for filtering Contacts records based on their last
            update. Example: 2025-01-01.
        statuses (GetApi20270101ResourcesFinanceContactsStatuses | Unset): Return only the
            Contacts in these vendor statuses. Contacts without a status match none of them. Example:
            ['active', 'onboarding'].
        exclude_archived (bool | Unset): Leave archived Contacts out. Contacts without a status
            are not archived, so they stay. Example: True.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | GetApi20270101ResourcesFinanceContactsResponse200]
    """

    kwargs = _get_kwargs(
        ids=ids,
        tax_ids=tax_ids,
        tax_id_country_code=tax_id_country_code,
        legal_name=legal_name,
        name=name,
        contact_type=contact_type,
        website=website,
        email=email,
        phone_number=phone_number,
        updated_from=updated_from,
        statuses=statuses,
        exclude_archived=exclude_archived,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    ids: list[str] | Unset = UNSET,
    tax_ids: list[str] | Unset = UNSET,
    tax_id_country_code: str | Unset = UNSET,
    legal_name: str | Unset = UNSET,
    name: str | Unset = UNSET,
    contact_type: GetApi20270101ResourcesFinanceContactsContactType | Unset = UNSET,
    website: str | Unset = UNSET,
    email: str | Unset = UNSET,
    phone_number: str | Unset = UNSET,
    updated_from: str | Unset = UNSET,
    statuses: GetApi20270101ResourcesFinanceContactsStatuses | Unset = UNSET,
    exclude_archived: bool | Unset = UNSET,
) -> ErrorResponse | GetApi20270101ResourcesFinanceContactsResponse200 | None:
    """Reads all Contacts

     Reads all Contacts

    Args:
        ids (list[str] | Unset): List of Contact IDs to filter by. Example: ['123', '456'].
        tax_ids (list[str] | Unset): List of Tax IDs to filter by. Example: ['X1234567',
            'B7654321'].
        tax_id_country_code (str | Unset): ISO 3166-1 alpha-2 code of the country the tax_ids
            belong to. The tax_ids filter also matches the same tax ID written with other spacing,
            punctuation or a leading label such as CIF or VAT, and with or without a VAT country
            prefix. A tax ID without a prefix then only matches contacts stored with this country's
            prefix; without this field, with any prefix. A tax ID with a prefix matches contacts
            stored without it only when they are from that country or have no country. Tax IDs need
            five digits, or eight characters with a digit, to match this way; any other only matches
            contacts that store exactly the same value. Example: ES.
        legal_name (str | Unset): Filter by partial match of a contact's legal name. Example:
            Google.
        name (str | Unset): The commercial name of the Contact. Example: Google.
        contact_type (GetApi20270101ResourcesFinanceContactsContactType | Unset): Type of the
            contact (defaults to Vendor). Example: vendor.
        website (str | Unset): The website of the Contact. Example: https://www.example.com.
        email (str | Unset): The email of the Contact. Example: contact@example.com.
        phone_number (str | Unset): The phone number of the Contact. Example: +1234567890.
        updated_from (str | Unset): Start date for filtering Contacts records based on their last
            update. Example: 2025-01-01.
        statuses (GetApi20270101ResourcesFinanceContactsStatuses | Unset): Return only the
            Contacts in these vendor statuses. Contacts without a status match none of them. Example:
            ['active', 'onboarding'].
        exclude_archived (bool | Unset): Leave archived Contacts out. Contacts without a status
            are not archived, so they stay. Example: True.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | GetApi20270101ResourcesFinanceContactsResponse200
    """

    return sync_detailed(
        client=client,
        ids=ids,
        tax_ids=tax_ids,
        tax_id_country_code=tax_id_country_code,
        legal_name=legal_name,
        name=name,
        contact_type=contact_type,
        website=website,
        email=email,
        phone_number=phone_number,
        updated_from=updated_from,
        statuses=statuses,
        exclude_archived=exclude_archived,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    ids: list[str] | Unset = UNSET,
    tax_ids: list[str] | Unset = UNSET,
    tax_id_country_code: str | Unset = UNSET,
    legal_name: str | Unset = UNSET,
    name: str | Unset = UNSET,
    contact_type: GetApi20270101ResourcesFinanceContactsContactType | Unset = UNSET,
    website: str | Unset = UNSET,
    email: str | Unset = UNSET,
    phone_number: str | Unset = UNSET,
    updated_from: str | Unset = UNSET,
    statuses: GetApi20270101ResourcesFinanceContactsStatuses | Unset = UNSET,
    exclude_archived: bool | Unset = UNSET,
) -> Response[ErrorResponse | GetApi20270101ResourcesFinanceContactsResponse200]:
    """Reads all Contacts

     Reads all Contacts

    Args:
        ids (list[str] | Unset): List of Contact IDs to filter by. Example: ['123', '456'].
        tax_ids (list[str] | Unset): List of Tax IDs to filter by. Example: ['X1234567',
            'B7654321'].
        tax_id_country_code (str | Unset): ISO 3166-1 alpha-2 code of the country the tax_ids
            belong to. The tax_ids filter also matches the same tax ID written with other spacing,
            punctuation or a leading label such as CIF or VAT, and with or without a VAT country
            prefix. A tax ID without a prefix then only matches contacts stored with this country's
            prefix; without this field, with any prefix. A tax ID with a prefix matches contacts
            stored without it only when they are from that country or have no country. Tax IDs need
            five digits, or eight characters with a digit, to match this way; any other only matches
            contacts that store exactly the same value. Example: ES.
        legal_name (str | Unset): Filter by partial match of a contact's legal name. Example:
            Google.
        name (str | Unset): The commercial name of the Contact. Example: Google.
        contact_type (GetApi20270101ResourcesFinanceContactsContactType | Unset): Type of the
            contact (defaults to Vendor). Example: vendor.
        website (str | Unset): The website of the Contact. Example: https://www.example.com.
        email (str | Unset): The email of the Contact. Example: contact@example.com.
        phone_number (str | Unset): The phone number of the Contact. Example: +1234567890.
        updated_from (str | Unset): Start date for filtering Contacts records based on their last
            update. Example: 2025-01-01.
        statuses (GetApi20270101ResourcesFinanceContactsStatuses | Unset): Return only the
            Contacts in these vendor statuses. Contacts without a status match none of them. Example:
            ['active', 'onboarding'].
        exclude_archived (bool | Unset): Leave archived Contacts out. Contacts without a status
            are not archived, so they stay. Example: True.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | GetApi20270101ResourcesFinanceContactsResponse200]
    """

    kwargs = _get_kwargs(
        ids=ids,
        tax_ids=tax_ids,
        tax_id_country_code=tax_id_country_code,
        legal_name=legal_name,
        name=name,
        contact_type=contact_type,
        website=website,
        email=email,
        phone_number=phone_number,
        updated_from=updated_from,
        statuses=statuses,
        exclude_archived=exclude_archived,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    ids: list[str] | Unset = UNSET,
    tax_ids: list[str] | Unset = UNSET,
    tax_id_country_code: str | Unset = UNSET,
    legal_name: str | Unset = UNSET,
    name: str | Unset = UNSET,
    contact_type: GetApi20270101ResourcesFinanceContactsContactType | Unset = UNSET,
    website: str | Unset = UNSET,
    email: str | Unset = UNSET,
    phone_number: str | Unset = UNSET,
    updated_from: str | Unset = UNSET,
    statuses: GetApi20270101ResourcesFinanceContactsStatuses | Unset = UNSET,
    exclude_archived: bool | Unset = UNSET,
) -> ErrorResponse | GetApi20270101ResourcesFinanceContactsResponse200 | None:
    """Reads all Contacts

     Reads all Contacts

    Args:
        ids (list[str] | Unset): List of Contact IDs to filter by. Example: ['123', '456'].
        tax_ids (list[str] | Unset): List of Tax IDs to filter by. Example: ['X1234567',
            'B7654321'].
        tax_id_country_code (str | Unset): ISO 3166-1 alpha-2 code of the country the tax_ids
            belong to. The tax_ids filter also matches the same tax ID written with other spacing,
            punctuation or a leading label such as CIF or VAT, and with or without a VAT country
            prefix. A tax ID without a prefix then only matches contacts stored with this country's
            prefix; without this field, with any prefix. A tax ID with a prefix matches contacts
            stored without it only when they are from that country or have no country. Tax IDs need
            five digits, or eight characters with a digit, to match this way; any other only matches
            contacts that store exactly the same value. Example: ES.
        legal_name (str | Unset): Filter by partial match of a contact's legal name. Example:
            Google.
        name (str | Unset): The commercial name of the Contact. Example: Google.
        contact_type (GetApi20270101ResourcesFinanceContactsContactType | Unset): Type of the
            contact (defaults to Vendor). Example: vendor.
        website (str | Unset): The website of the Contact. Example: https://www.example.com.
        email (str | Unset): The email of the Contact. Example: contact@example.com.
        phone_number (str | Unset): The phone number of the Contact. Example: +1234567890.
        updated_from (str | Unset): Start date for filtering Contacts records based on their last
            update. Example: 2025-01-01.
        statuses (GetApi20270101ResourcesFinanceContactsStatuses | Unset): Return only the
            Contacts in these vendor statuses. Contacts without a status match none of them. Example:
            ['active', 'onboarding'].
        exclude_archived (bool | Unset): Leave archived Contacts out. Contacts without a status
            are not archived, so they stay. Example: True.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | GetApi20270101ResourcesFinanceContactsResponse200
    """

    return (
        await asyncio_detailed(
            client=client,
            ids=ids,
            tax_ids=tax_ids,
            tax_id_country_code=tax_id_country_code,
            legal_name=legal_name,
            name=name,
            contact_type=contact_type,
            website=website,
            email=email,
            phone_number=phone_number,
            updated_from=updated_from,
            statuses=statuses,
            exclude_archived=exclude_archived,
        )
    ).parsed
