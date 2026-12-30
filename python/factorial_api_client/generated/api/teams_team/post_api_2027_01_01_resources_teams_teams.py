from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.post_api_20270101_resources_teams_teams_body import (
    PostApi20270101ResourcesTeamsTeamsBody,
)
from ...models.teams_team import TeamsTeam
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: PostApi20270101ResourcesTeamsTeamsBody | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/2027-01-01/resources/teams/teams",
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> TeamsTeam | None:
    if response.status_code == 201:
        response_201 = TeamsTeam.from_dict(response.json())

        return response_201

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[TeamsTeam]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: PostApi20270101ResourcesTeamsTeamsBody | Unset = UNSET,
) -> Response[TeamsTeam]:
    """Creates a Team

     Create a team with a given name. Passing `parent_team_id` creates it as a sub-team of that parent
    (nested teams): it requires the nested teams feature — companies without it get a validation error —
    plus permission to manage the parent team. The hierarchy has a maximum depth, and a request that
    would exceed it is rejected with an error stating the limit.

    Args:
        body (PostApi20270101ResourcesTeamsTeamsBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[TeamsTeam]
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
    body: PostApi20270101ResourcesTeamsTeamsBody | Unset = UNSET,
) -> TeamsTeam | None:
    """Creates a Team

     Create a team with a given name. Passing `parent_team_id` creates it as a sub-team of that parent
    (nested teams): it requires the nested teams feature — companies without it get a validation error —
    plus permission to manage the parent team. The hierarchy has a maximum depth, and a request that
    would exceed it is rejected with an error stating the limit.

    Args:
        body (PostApi20270101ResourcesTeamsTeamsBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        TeamsTeam
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: PostApi20270101ResourcesTeamsTeamsBody | Unset = UNSET,
) -> Response[TeamsTeam]:
    """Creates a Team

     Create a team with a given name. Passing `parent_team_id` creates it as a sub-team of that parent
    (nested teams): it requires the nested teams feature — companies without it get a validation error —
    plus permission to manage the parent team. The hierarchy has a maximum depth, and a request that
    would exceed it is rejected with an error stating the limit.

    Args:
        body (PostApi20270101ResourcesTeamsTeamsBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[TeamsTeam]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: PostApi20270101ResourcesTeamsTeamsBody | Unset = UNSET,
) -> TeamsTeam | None:
    """Creates a Team

     Create a team with a given name. Passing `parent_team_id` creates it as a sub-team of that parent
    (nested teams): it requires the nested teams feature — companies without it get a validation error —
    plus permission to manage the parent team. The hierarchy has a maximum depth, and a request that
    would exceed it is rejected with an error stating the limit.

    Args:
        body (PostApi20270101ResourcesTeamsTeamsBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        TeamsTeam
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
