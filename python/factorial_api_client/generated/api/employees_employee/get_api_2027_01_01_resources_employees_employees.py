from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.get_api_20270101_resources_employees_employees_response_200 import (
    GetApi20270101ResourcesEmployeesEmployeesResponse200,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    ids: list[str] | Unset = UNSET,
    access_ids: list[str] | Unset = UNSET,
    emails: list[str] | Unset = UNSET,
    full_text_name: str | Unset = UNSET,
    include_locations: bool | Unset = False,
    updated_at_gteq: str | Unset = UNSET,
    legal_entity_ids: list[str] | Unset = UNSET,
    company_identifier: str | Unset = UNSET,
    identifiers: list[str] | Unset = UNSET,
    social_security_numbers: list[str] | Unset = UNSET,
    phone_numbers: list[str] | Unset = UNSET,
    only_active: bool,
    team_ids: list[str] | Unset = UNSET,
    location_ids: list[str] | Unset = UNSET,
    only_managers: bool,
    name_starts_with: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_ids: list[str] | Unset = UNSET
    if not isinstance(ids, Unset):
        json_ids = ids

    params["ids[]"] = json_ids

    json_access_ids: list[str] | Unset = UNSET
    if not isinstance(access_ids, Unset):
        json_access_ids = access_ids

    params["access_ids[]"] = json_access_ids

    json_emails: list[str] | Unset = UNSET
    if not isinstance(emails, Unset):
        json_emails = emails

    params["emails[]"] = json_emails

    params["full_text_name"] = full_text_name

    params["include_locations"] = include_locations

    params["updated_at_gteq"] = updated_at_gteq

    json_legal_entity_ids: list[str] | Unset = UNSET
    if not isinstance(legal_entity_ids, Unset):
        json_legal_entity_ids = legal_entity_ids

    params["legal_entity_ids[]"] = json_legal_entity_ids

    params["company_identifier"] = company_identifier

    json_identifiers: list[str] | Unset = UNSET
    if not isinstance(identifiers, Unset):
        json_identifiers = identifiers

    params["identifiers[]"] = json_identifiers

    json_social_security_numbers: list[str] | Unset = UNSET
    if not isinstance(social_security_numbers, Unset):
        json_social_security_numbers = social_security_numbers

    params["social_security_numbers[]"] = json_social_security_numbers

    json_phone_numbers: list[str] | Unset = UNSET
    if not isinstance(phone_numbers, Unset):
        json_phone_numbers = phone_numbers

    params["phone_numbers[]"] = json_phone_numbers

    params["only_active"] = only_active

    json_team_ids: list[str] | Unset = UNSET
    if not isinstance(team_ids, Unset):
        json_team_ids = team_ids

    params["team_ids[]"] = json_team_ids

    json_location_ids: list[str] | Unset = UNSET
    if not isinstance(location_ids, Unset):
        json_location_ids = location_ids

    params["location_ids[]"] = json_location_ids

    params["only_managers"] = only_managers

    params["name_starts_with"] = name_starts_with

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/2027-01-01/resources/employees/employees",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | GetApi20270101ResourcesEmployeesEmployeesResponse200 | None:
    if response.status_code == 200:
        response_200 = GetApi20270101ResourcesEmployeesEmployeesResponse200.from_dict(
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
) -> Response[ErrorResponse | GetApi20270101ResourcesEmployeesEmployeesResponse200]:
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
    access_ids: list[str] | Unset = UNSET,
    emails: list[str] | Unset = UNSET,
    full_text_name: str | Unset = UNSET,
    include_locations: bool | Unset = False,
    updated_at_gteq: str | Unset = UNSET,
    legal_entity_ids: list[str] | Unset = UNSET,
    company_identifier: str | Unset = UNSET,
    identifiers: list[str] | Unset = UNSET,
    social_security_numbers: list[str] | Unset = UNSET,
    phone_numbers: list[str] | Unset = UNSET,
    only_active: bool,
    team_ids: list[str] | Unset = UNSET,
    location_ids: list[str] | Unset = UNSET,
    only_managers: bool,
    name_starts_with: str | Unset = UNSET,
) -> Response[ErrorResponse | GetApi20270101ResourcesEmployeesEmployeesResponse200]:
    """Reads all Employees

     Only admins can see all the employees' information, regular users will get a restricted version of
    the payload as a response based on the permission set by the admin

    Args:
        ids (list[str] | Unset): Return only the employees with these ids. Ids outside what the
            reader may see are dropped, rather than failing the whole read. Example: ['1', '2', '3'].
        access_ids (list[str] | Unset): filter by employee access ids. Example: ['1', '2', '3'].
        emails (list[str] | Unset): filter by employee emails. Example: ['ana@factorial.com',
            'john@factorial.com'].
        full_text_name (str | Unset): filter by employee name. Example: Ana Lopez Perez.
        include_locations (bool | Unset): Include all assigned workplace IDs in location_ids.
            Defaults to false, which returns null for that field. Default: False. Example: True.
        updated_at_gteq (str | Unset): Filter employees by their latest update timestamp
            (`updated_at`), on or after this date. Only the date is considered; any time component is
            ignored (matching starts at 00:00:00 of the given date). Note: `updated_at` only stores
            the most recent update, so an employee updated multiple times is matched solely by its
            latest update, not by earlier ones. Example: 2024-01-01.
        legal_entity_ids (list[str] | Unset): Return only the employees whose contract is under
            these legal entities. Example: ['1', '2'].
        company_identifier (str | Unset): filter by employee company identifier. Example:
            bb9d281e.
        identifiers (list[str] | Unset): Return only the employees whose identity document (the
            `identifier` field: national ID, NIE, passport…) is one of these. Dots, dashes, spaces,
            letter case and leading zeros are ignored, so `12.345.678-z` and `0012345678Z` both find
            an employee stored as `12345678Z`. At most 100 values. Combined with
            `social_security_numbers`, an employee has to match both. Terminated employees you can see
            are matched too; add `only_active` to leave them out. Only employees whose personal
            information you can read are matched. Example: ['QKG587532Y', '12345678Z'].
        social_security_numbers (list[str] | Unset): Return only the employees whose social
            security number (the `social_security_number` field; in Spain, the NUSS or NAF) is one of
            these. Anything other than a digit is ignored, and so are leading zeros, so
            `08/08511662/35` finds an employee stored as `080851166235`. At most 100 values. Combined
            with `identifiers`, an employee has to match both. Terminated employees you can see are
            matched too; add `only_active` to leave them out. Only employees whose personal
            information you can read are matched. Example: ['150126298420', '080851166235'].
        phone_numbers (list[str] | Unset): Return only the employees whose phone is one of these
            international numbers, country code included. The response shows the number as
            `phone_number`; the country code is stored apart and is not returned. Anything other than
            a digit is ignored, and so are leading zeros, so `0034 600-11-22-33` and `+34600112233`
            are the same number. Each number first matches employees stored with that full number;
            only when none is found, it matches employees whose stored number, of at least 6 digits,
            it ends with and whose stored country code, if any, it starts with, which finds a number
            saved without its country code. A number sent without its country code matches that
            national number under any country code. Values longer than 15 digits are ignored. At most
            100 values. Combined with `identifiers` or `social_security_numbers`, an employee has to
            match all of them. The fallback is decided after every other filter except the name
            search. Terminated employees you can see are matched too; add `only_active` to leave them
            out. Only employees whose contact details you can read are matched. Example:
            ['+34657483987', '+447700900123'].
        only_active (bool): Set to true to keep only the employees not terminated as of today:
            those with no termination date, or one still in the future. Passing false has no effect,
            and it is ignored altogether when `include_active_and_terminated` is set. Example: True.
        team_ids (list[str] | Unset): Return only the employees who belong to these teams.
            Example: ['1', '2'].
        location_ids (list[str] | Unset): Return only the employees whose default workplace is one
            of these locations. Example: ['1', '2'].
        only_managers (bool): Set to true to return only the employees who have at least one
            direct report. Passing false has no effect. Example: True.
        name_starts_with (str | Unset): filter by employee names that start with the given text.
            Example: Ana.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | GetApi20270101ResourcesEmployeesEmployeesResponse200]
    """

    kwargs = _get_kwargs(
        ids=ids,
        access_ids=access_ids,
        emails=emails,
        full_text_name=full_text_name,
        include_locations=include_locations,
        updated_at_gteq=updated_at_gteq,
        legal_entity_ids=legal_entity_ids,
        company_identifier=company_identifier,
        identifiers=identifiers,
        social_security_numbers=social_security_numbers,
        phone_numbers=phone_numbers,
        only_active=only_active,
        team_ids=team_ids,
        location_ids=location_ids,
        only_managers=only_managers,
        name_starts_with=name_starts_with,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    ids: list[str] | Unset = UNSET,
    access_ids: list[str] | Unset = UNSET,
    emails: list[str] | Unset = UNSET,
    full_text_name: str | Unset = UNSET,
    include_locations: bool | Unset = False,
    updated_at_gteq: str | Unset = UNSET,
    legal_entity_ids: list[str] | Unset = UNSET,
    company_identifier: str | Unset = UNSET,
    identifiers: list[str] | Unset = UNSET,
    social_security_numbers: list[str] | Unset = UNSET,
    phone_numbers: list[str] | Unset = UNSET,
    only_active: bool,
    team_ids: list[str] | Unset = UNSET,
    location_ids: list[str] | Unset = UNSET,
    only_managers: bool,
    name_starts_with: str | Unset = UNSET,
) -> ErrorResponse | GetApi20270101ResourcesEmployeesEmployeesResponse200 | None:
    """Reads all Employees

     Only admins can see all the employees' information, regular users will get a restricted version of
    the payload as a response based on the permission set by the admin

    Args:
        ids (list[str] | Unset): Return only the employees with these ids. Ids outside what the
            reader may see are dropped, rather than failing the whole read. Example: ['1', '2', '3'].
        access_ids (list[str] | Unset): filter by employee access ids. Example: ['1', '2', '3'].
        emails (list[str] | Unset): filter by employee emails. Example: ['ana@factorial.com',
            'john@factorial.com'].
        full_text_name (str | Unset): filter by employee name. Example: Ana Lopez Perez.
        include_locations (bool | Unset): Include all assigned workplace IDs in location_ids.
            Defaults to false, which returns null for that field. Default: False. Example: True.
        updated_at_gteq (str | Unset): Filter employees by their latest update timestamp
            (`updated_at`), on or after this date. Only the date is considered; any time component is
            ignored (matching starts at 00:00:00 of the given date). Note: `updated_at` only stores
            the most recent update, so an employee updated multiple times is matched solely by its
            latest update, not by earlier ones. Example: 2024-01-01.
        legal_entity_ids (list[str] | Unset): Return only the employees whose contract is under
            these legal entities. Example: ['1', '2'].
        company_identifier (str | Unset): filter by employee company identifier. Example:
            bb9d281e.
        identifiers (list[str] | Unset): Return only the employees whose identity document (the
            `identifier` field: national ID, NIE, passport…) is one of these. Dots, dashes, spaces,
            letter case and leading zeros are ignored, so `12.345.678-z` and `0012345678Z` both find
            an employee stored as `12345678Z`. At most 100 values. Combined with
            `social_security_numbers`, an employee has to match both. Terminated employees you can see
            are matched too; add `only_active` to leave them out. Only employees whose personal
            information you can read are matched. Example: ['QKG587532Y', '12345678Z'].
        social_security_numbers (list[str] | Unset): Return only the employees whose social
            security number (the `social_security_number` field; in Spain, the NUSS or NAF) is one of
            these. Anything other than a digit is ignored, and so are leading zeros, so
            `08/08511662/35` finds an employee stored as `080851166235`. At most 100 values. Combined
            with `identifiers`, an employee has to match both. Terminated employees you can see are
            matched too; add `only_active` to leave them out. Only employees whose personal
            information you can read are matched. Example: ['150126298420', '080851166235'].
        phone_numbers (list[str] | Unset): Return only the employees whose phone is one of these
            international numbers, country code included. The response shows the number as
            `phone_number`; the country code is stored apart and is not returned. Anything other than
            a digit is ignored, and so are leading zeros, so `0034 600-11-22-33` and `+34600112233`
            are the same number. Each number first matches employees stored with that full number;
            only when none is found, it matches employees whose stored number, of at least 6 digits,
            it ends with and whose stored country code, if any, it starts with, which finds a number
            saved without its country code. A number sent without its country code matches that
            national number under any country code. Values longer than 15 digits are ignored. At most
            100 values. Combined with `identifiers` or `social_security_numbers`, an employee has to
            match all of them. The fallback is decided after every other filter except the name
            search. Terminated employees you can see are matched too; add `only_active` to leave them
            out. Only employees whose contact details you can read are matched. Example:
            ['+34657483987', '+447700900123'].
        only_active (bool): Set to true to keep only the employees not terminated as of today:
            those with no termination date, or one still in the future. Passing false has no effect,
            and it is ignored altogether when `include_active_and_terminated` is set. Example: True.
        team_ids (list[str] | Unset): Return only the employees who belong to these teams.
            Example: ['1', '2'].
        location_ids (list[str] | Unset): Return only the employees whose default workplace is one
            of these locations. Example: ['1', '2'].
        only_managers (bool): Set to true to return only the employees who have at least one
            direct report. Passing false has no effect. Example: True.
        name_starts_with (str | Unset): filter by employee names that start with the given text.
            Example: Ana.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | GetApi20270101ResourcesEmployeesEmployeesResponse200
    """

    return sync_detailed(
        client=client,
        ids=ids,
        access_ids=access_ids,
        emails=emails,
        full_text_name=full_text_name,
        include_locations=include_locations,
        updated_at_gteq=updated_at_gteq,
        legal_entity_ids=legal_entity_ids,
        company_identifier=company_identifier,
        identifiers=identifiers,
        social_security_numbers=social_security_numbers,
        phone_numbers=phone_numbers,
        only_active=only_active,
        team_ids=team_ids,
        location_ids=location_ids,
        only_managers=only_managers,
        name_starts_with=name_starts_with,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    ids: list[str] | Unset = UNSET,
    access_ids: list[str] | Unset = UNSET,
    emails: list[str] | Unset = UNSET,
    full_text_name: str | Unset = UNSET,
    include_locations: bool | Unset = False,
    updated_at_gteq: str | Unset = UNSET,
    legal_entity_ids: list[str] | Unset = UNSET,
    company_identifier: str | Unset = UNSET,
    identifiers: list[str] | Unset = UNSET,
    social_security_numbers: list[str] | Unset = UNSET,
    phone_numbers: list[str] | Unset = UNSET,
    only_active: bool,
    team_ids: list[str] | Unset = UNSET,
    location_ids: list[str] | Unset = UNSET,
    only_managers: bool,
    name_starts_with: str | Unset = UNSET,
) -> Response[ErrorResponse | GetApi20270101ResourcesEmployeesEmployeesResponse200]:
    """Reads all Employees

     Only admins can see all the employees' information, regular users will get a restricted version of
    the payload as a response based on the permission set by the admin

    Args:
        ids (list[str] | Unset): Return only the employees with these ids. Ids outside what the
            reader may see are dropped, rather than failing the whole read. Example: ['1', '2', '3'].
        access_ids (list[str] | Unset): filter by employee access ids. Example: ['1', '2', '3'].
        emails (list[str] | Unset): filter by employee emails. Example: ['ana@factorial.com',
            'john@factorial.com'].
        full_text_name (str | Unset): filter by employee name. Example: Ana Lopez Perez.
        include_locations (bool | Unset): Include all assigned workplace IDs in location_ids.
            Defaults to false, which returns null for that field. Default: False. Example: True.
        updated_at_gteq (str | Unset): Filter employees by their latest update timestamp
            (`updated_at`), on or after this date. Only the date is considered; any time component is
            ignored (matching starts at 00:00:00 of the given date). Note: `updated_at` only stores
            the most recent update, so an employee updated multiple times is matched solely by its
            latest update, not by earlier ones. Example: 2024-01-01.
        legal_entity_ids (list[str] | Unset): Return only the employees whose contract is under
            these legal entities. Example: ['1', '2'].
        company_identifier (str | Unset): filter by employee company identifier. Example:
            bb9d281e.
        identifiers (list[str] | Unset): Return only the employees whose identity document (the
            `identifier` field: national ID, NIE, passport…) is one of these. Dots, dashes, spaces,
            letter case and leading zeros are ignored, so `12.345.678-z` and `0012345678Z` both find
            an employee stored as `12345678Z`. At most 100 values. Combined with
            `social_security_numbers`, an employee has to match both. Terminated employees you can see
            are matched too; add `only_active` to leave them out. Only employees whose personal
            information you can read are matched. Example: ['QKG587532Y', '12345678Z'].
        social_security_numbers (list[str] | Unset): Return only the employees whose social
            security number (the `social_security_number` field; in Spain, the NUSS or NAF) is one of
            these. Anything other than a digit is ignored, and so are leading zeros, so
            `08/08511662/35` finds an employee stored as `080851166235`. At most 100 values. Combined
            with `identifiers`, an employee has to match both. Terminated employees you can see are
            matched too; add `only_active` to leave them out. Only employees whose personal
            information you can read are matched. Example: ['150126298420', '080851166235'].
        phone_numbers (list[str] | Unset): Return only the employees whose phone is one of these
            international numbers, country code included. The response shows the number as
            `phone_number`; the country code is stored apart and is not returned. Anything other than
            a digit is ignored, and so are leading zeros, so `0034 600-11-22-33` and `+34600112233`
            are the same number. Each number first matches employees stored with that full number;
            only when none is found, it matches employees whose stored number, of at least 6 digits,
            it ends with and whose stored country code, if any, it starts with, which finds a number
            saved without its country code. A number sent without its country code matches that
            national number under any country code. Values longer than 15 digits are ignored. At most
            100 values. Combined with `identifiers` or `social_security_numbers`, an employee has to
            match all of them. The fallback is decided after every other filter except the name
            search. Terminated employees you can see are matched too; add `only_active` to leave them
            out. Only employees whose contact details you can read are matched. Example:
            ['+34657483987', '+447700900123'].
        only_active (bool): Set to true to keep only the employees not terminated as of today:
            those with no termination date, or one still in the future. Passing false has no effect,
            and it is ignored altogether when `include_active_and_terminated` is set. Example: True.
        team_ids (list[str] | Unset): Return only the employees who belong to these teams.
            Example: ['1', '2'].
        location_ids (list[str] | Unset): Return only the employees whose default workplace is one
            of these locations. Example: ['1', '2'].
        only_managers (bool): Set to true to return only the employees who have at least one
            direct report. Passing false has no effect. Example: True.
        name_starts_with (str | Unset): filter by employee names that start with the given text.
            Example: Ana.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | GetApi20270101ResourcesEmployeesEmployeesResponse200]
    """

    kwargs = _get_kwargs(
        ids=ids,
        access_ids=access_ids,
        emails=emails,
        full_text_name=full_text_name,
        include_locations=include_locations,
        updated_at_gteq=updated_at_gteq,
        legal_entity_ids=legal_entity_ids,
        company_identifier=company_identifier,
        identifiers=identifiers,
        social_security_numbers=social_security_numbers,
        phone_numbers=phone_numbers,
        only_active=only_active,
        team_ids=team_ids,
        location_ids=location_ids,
        only_managers=only_managers,
        name_starts_with=name_starts_with,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    ids: list[str] | Unset = UNSET,
    access_ids: list[str] | Unset = UNSET,
    emails: list[str] | Unset = UNSET,
    full_text_name: str | Unset = UNSET,
    include_locations: bool | Unset = False,
    updated_at_gteq: str | Unset = UNSET,
    legal_entity_ids: list[str] | Unset = UNSET,
    company_identifier: str | Unset = UNSET,
    identifiers: list[str] | Unset = UNSET,
    social_security_numbers: list[str] | Unset = UNSET,
    phone_numbers: list[str] | Unset = UNSET,
    only_active: bool,
    team_ids: list[str] | Unset = UNSET,
    location_ids: list[str] | Unset = UNSET,
    only_managers: bool,
    name_starts_with: str | Unset = UNSET,
) -> ErrorResponse | GetApi20270101ResourcesEmployeesEmployeesResponse200 | None:
    """Reads all Employees

     Only admins can see all the employees' information, regular users will get a restricted version of
    the payload as a response based on the permission set by the admin

    Args:
        ids (list[str] | Unset): Return only the employees with these ids. Ids outside what the
            reader may see are dropped, rather than failing the whole read. Example: ['1', '2', '3'].
        access_ids (list[str] | Unset): filter by employee access ids. Example: ['1', '2', '3'].
        emails (list[str] | Unset): filter by employee emails. Example: ['ana@factorial.com',
            'john@factorial.com'].
        full_text_name (str | Unset): filter by employee name. Example: Ana Lopez Perez.
        include_locations (bool | Unset): Include all assigned workplace IDs in location_ids.
            Defaults to false, which returns null for that field. Default: False. Example: True.
        updated_at_gteq (str | Unset): Filter employees by their latest update timestamp
            (`updated_at`), on or after this date. Only the date is considered; any time component is
            ignored (matching starts at 00:00:00 of the given date). Note: `updated_at` only stores
            the most recent update, so an employee updated multiple times is matched solely by its
            latest update, not by earlier ones. Example: 2024-01-01.
        legal_entity_ids (list[str] | Unset): Return only the employees whose contract is under
            these legal entities. Example: ['1', '2'].
        company_identifier (str | Unset): filter by employee company identifier. Example:
            bb9d281e.
        identifiers (list[str] | Unset): Return only the employees whose identity document (the
            `identifier` field: national ID, NIE, passport…) is one of these. Dots, dashes, spaces,
            letter case and leading zeros are ignored, so `12.345.678-z` and `0012345678Z` both find
            an employee stored as `12345678Z`. At most 100 values. Combined with
            `social_security_numbers`, an employee has to match both. Terminated employees you can see
            are matched too; add `only_active` to leave them out. Only employees whose personal
            information you can read are matched. Example: ['QKG587532Y', '12345678Z'].
        social_security_numbers (list[str] | Unset): Return only the employees whose social
            security number (the `social_security_number` field; in Spain, the NUSS or NAF) is one of
            these. Anything other than a digit is ignored, and so are leading zeros, so
            `08/08511662/35` finds an employee stored as `080851166235`. At most 100 values. Combined
            with `identifiers`, an employee has to match both. Terminated employees you can see are
            matched too; add `only_active` to leave them out. Only employees whose personal
            information you can read are matched. Example: ['150126298420', '080851166235'].
        phone_numbers (list[str] | Unset): Return only the employees whose phone is one of these
            international numbers, country code included. The response shows the number as
            `phone_number`; the country code is stored apart and is not returned. Anything other than
            a digit is ignored, and so are leading zeros, so `0034 600-11-22-33` and `+34600112233`
            are the same number. Each number first matches employees stored with that full number;
            only when none is found, it matches employees whose stored number, of at least 6 digits,
            it ends with and whose stored country code, if any, it starts with, which finds a number
            saved without its country code. A number sent without its country code matches that
            national number under any country code. Values longer than 15 digits are ignored. At most
            100 values. Combined with `identifiers` or `social_security_numbers`, an employee has to
            match all of them. The fallback is decided after every other filter except the name
            search. Terminated employees you can see are matched too; add `only_active` to leave them
            out. Only employees whose contact details you can read are matched. Example:
            ['+34657483987', '+447700900123'].
        only_active (bool): Set to true to keep only the employees not terminated as of today:
            those with no termination date, or one still in the future. Passing false has no effect,
            and it is ignored altogether when `include_active_and_terminated` is set. Example: True.
        team_ids (list[str] | Unset): Return only the employees who belong to these teams.
            Example: ['1', '2'].
        location_ids (list[str] | Unset): Return only the employees whose default workplace is one
            of these locations. Example: ['1', '2'].
        only_managers (bool): Set to true to return only the employees who have at least one
            direct report. Passing false has no effect. Example: True.
        name_starts_with (str | Unset): filter by employee names that start with the given text.
            Example: Ana.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | GetApi20270101ResourcesEmployeesEmployeesResponse200
    """

    return (
        await asyncio_detailed(
            client=client,
            ids=ids,
            access_ids=access_ids,
            emails=emails,
            full_text_name=full_text_name,
            include_locations=include_locations,
            updated_at_gteq=updated_at_gteq,
            legal_entity_ids=legal_entity_ids,
            company_identifier=company_identifier,
            identifiers=identifiers,
            social_security_numbers=social_security_numbers,
            phone_numbers=phone_numbers,
            only_active=only_active,
            team_ids=team_ids,
            location_ids=location_ids,
            only_managers=only_managers,
            name_starts_with=name_starts_with,
        )
    ).parsed
