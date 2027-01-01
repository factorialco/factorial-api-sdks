from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.contracts_employment import ContractsEmployment
from ...types import Response


def _get_kwargs(
    id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/2027-01-01/resources/contracts/employments/{id}".format(
            id=quote(str(id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ContractsEmployment | None:
    if response.status_code == 200:
        response_200 = ContractsEmployment.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ContractsEmployment]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: str,
    *,
    client: AuthenticatedClient,
) -> Response[ContractsEmployment]:
    """Reads a single Employment

     Returns visible employments, including ended jobs and jobs without contracts. For lists, omit
    employee_ids to include all visible employees. Each listed job must match all supplied filters.
    Mixed IDs return only visible matches. Use page and limit for pagination. Document uploads have
    separate eligibility checks.

    Args:
        id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ContractsEmployment]
    """

    kwargs = _get_kwargs(
        id=id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: str,
    *,
    client: AuthenticatedClient,
) -> ContractsEmployment | None:
    """Reads a single Employment

     Returns visible employments, including ended jobs and jobs without contracts. For lists, omit
    employee_ids to include all visible employees. Each listed job must match all supplied filters.
    Mixed IDs return only visible matches. Use page and limit for pagination. Document uploads have
    separate eligibility checks.

    Args:
        id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ContractsEmployment
    """

    return sync_detailed(
        id=id,
        client=client,
    ).parsed


async def asyncio_detailed(
    id: str,
    *,
    client: AuthenticatedClient,
) -> Response[ContractsEmployment]:
    """Reads a single Employment

     Returns visible employments, including ended jobs and jobs without contracts. For lists, omit
    employee_ids to include all visible employees. Each listed job must match all supplied filters.
    Mixed IDs return only visible matches. Use page and limit for pagination. Document uploads have
    separate eligibility checks.

    Args:
        id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ContractsEmployment]
    """

    kwargs = _get_kwargs(
        id=id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: str,
    *,
    client: AuthenticatedClient,
) -> ContractsEmployment | None:
    """Reads a single Employment

     Returns visible employments, including ended jobs and jobs without contracts. For lists, omit
    employee_ids to include all visible employees. Each listed job must match all supplied filters.
    Mixed IDs return only visible matches. Use page and limit for pagination. Document uploads have
    separate eligibility checks.

    Args:
        id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ContractsEmployment
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
        )
    ).parsed
