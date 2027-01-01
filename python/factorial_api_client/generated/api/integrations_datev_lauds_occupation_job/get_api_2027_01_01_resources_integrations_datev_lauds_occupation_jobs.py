from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_api_20270101_resources_integrations_datev_lauds_occupation_jobs_response_200 import (
    GetApi20270101ResourcesIntegrationsDatevLaudsOccupationJobsResponse200,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    company_id: str,
    unmapped_only: bool | Unset = False,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["company_id"] = company_id

    params["unmapped_only"] = unmapped_only

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/2027-01-01/resources/integrations_datev_lauds/occupation_jobs",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> GetApi20270101ResourcesIntegrationsDatevLaudsOccupationJobsResponse200 | None:
    if response.status_code == 200:
        response_200 = (
            GetApi20270101ResourcesIntegrationsDatevLaudsOccupationJobsResponse200.from_dict(
                response.json()
            )
        )

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[GetApi20270101ResourcesIntegrationsDatevLaudsOccupationJobsResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    company_id: str,
    unmapped_only: bool | Unset = False,
) -> Response[GetApi20270101ResourcesIntegrationsDatevLaudsOccupationJobsResponse200]:
    """Reads all Occupation jobs

     Lists the jobs a company employs people in and the active roles of its job catalog that nobody holds
    yet (`employee_count` 0), each with its confirmed Tätigkeitsschlüssel mapping or the code the
    suggester proposes. The list is not paged; every job comes back in one response. Job titles are
    translated to German in batches to find a proposal; no new batch starts once 20 seconds have passed,
    but a batch already under way finishes, so the read can take longer. A title left untranslated gets
    a proposal only when it matches an official wording exactly, so a proposal can be missing until a
    later read finds the finished translations cached.

    Args:
        company_id (str): The company whose jobs are listed. Example: 1.
        unmapped_only (bool | Unset): Only the jobs still waiting on a decision. Defaults to
            false. Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetApi20270101ResourcesIntegrationsDatevLaudsOccupationJobsResponse200]
    """

    kwargs = _get_kwargs(
        company_id=company_id,
        unmapped_only=unmapped_only,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    company_id: str,
    unmapped_only: bool | Unset = False,
) -> GetApi20270101ResourcesIntegrationsDatevLaudsOccupationJobsResponse200 | None:
    """Reads all Occupation jobs

     Lists the jobs a company employs people in and the active roles of its job catalog that nobody holds
    yet (`employee_count` 0), each with its confirmed Tätigkeitsschlüssel mapping or the code the
    suggester proposes. The list is not paged; every job comes back in one response. Job titles are
    translated to German in batches to find a proposal; no new batch starts once 20 seconds have passed,
    but a batch already under way finishes, so the read can take longer. A title left untranslated gets
    a proposal only when it matches an official wording exactly, so a proposal can be missing until a
    later read finds the finished translations cached.

    Args:
        company_id (str): The company whose jobs are listed. Example: 1.
        unmapped_only (bool | Unset): Only the jobs still waiting on a decision. Defaults to
            false. Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetApi20270101ResourcesIntegrationsDatevLaudsOccupationJobsResponse200
    """

    return sync_detailed(
        client=client,
        company_id=company_id,
        unmapped_only=unmapped_only,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    company_id: str,
    unmapped_only: bool | Unset = False,
) -> Response[GetApi20270101ResourcesIntegrationsDatevLaudsOccupationJobsResponse200]:
    """Reads all Occupation jobs

     Lists the jobs a company employs people in and the active roles of its job catalog that nobody holds
    yet (`employee_count` 0), each with its confirmed Tätigkeitsschlüssel mapping or the code the
    suggester proposes. The list is not paged; every job comes back in one response. Job titles are
    translated to German in batches to find a proposal; no new batch starts once 20 seconds have passed,
    but a batch already under way finishes, so the read can take longer. A title left untranslated gets
    a proposal only when it matches an official wording exactly, so a proposal can be missing until a
    later read finds the finished translations cached.

    Args:
        company_id (str): The company whose jobs are listed. Example: 1.
        unmapped_only (bool | Unset): Only the jobs still waiting on a decision. Defaults to
            false. Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetApi20270101ResourcesIntegrationsDatevLaudsOccupationJobsResponse200]
    """

    kwargs = _get_kwargs(
        company_id=company_id,
        unmapped_only=unmapped_only,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    company_id: str,
    unmapped_only: bool | Unset = False,
) -> GetApi20270101ResourcesIntegrationsDatevLaudsOccupationJobsResponse200 | None:
    """Reads all Occupation jobs

     Lists the jobs a company employs people in and the active roles of its job catalog that nobody holds
    yet (`employee_count` 0), each with its confirmed Tätigkeitsschlüssel mapping or the code the
    suggester proposes. The list is not paged; every job comes back in one response. Job titles are
    translated to German in batches to find a proposal; no new batch starts once 20 seconds have passed,
    but a batch already under way finishes, so the read can take longer. A title left untranslated gets
    a proposal only when it matches an official wording exactly, so a proposal can be missing until a
    later read finds the finished translations cached.

    Args:
        company_id (str): The company whose jobs are listed. Example: 1.
        unmapped_only (bool | Unset): Only the jobs still waiting on a decision. Defaults to
            false. Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetApi20270101ResourcesIntegrationsDatevLaudsOccupationJobsResponse200
    """

    return (
        await asyncio_detailed(
            client=client,
            company_id=company_id,
            unmapped_only=unmapped_only,
        )
    ).parsed
