from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.get_api_20270101_resources_trainings_training_class_memberships_response_200 import (
    GetApi20270101ResourcesTrainingsTrainingClassMembershipsResponse200,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    ids: list[str] | Unset = UNSET,
    training_class_id: str | Unset = UNSET,
    training_class_ids: list[str] | Unset = UNSET,
    access_id: str | Unset = UNSET,
    employee_id: str | Unset = UNSET,
    training_id: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_ids: list[str] | Unset = UNSET
    if not isinstance(ids, Unset):
        json_ids = ids

    params["ids[]"] = json_ids

    params["training_class_id"] = training_class_id

    json_training_class_ids: list[str] | Unset = UNSET
    if not isinstance(training_class_ids, Unset):
        json_training_class_ids = training_class_ids

    params["training_class_ids[]"] = json_training_class_ids

    params["access_id"] = access_id

    params["employee_id"] = employee_id

    params["training_id"] = training_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/2027-01-01/resources/trainings/training_class_memberships",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | GetApi20270101ResourcesTrainingsTrainingClassMembershipsResponse200 | None:
    if response.status_code == 200:
        response_200 = (
            GetApi20270101ResourcesTrainingsTrainingClassMembershipsResponse200.from_dict(
                response.json()
            )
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
) -> Response[ErrorResponse | GetApi20270101ResourcesTrainingsTrainingClassMembershipsResponse200]:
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
    training_class_id: str | Unset = UNSET,
    training_class_ids: list[str] | Unset = UNSET,
    access_id: str | Unset = UNSET,
    employee_id: str | Unset = UNSET,
    training_id: str | Unset = UNSET,
) -> Response[ErrorResponse | GetApi20270101ResourcesTrainingsTrainingClassMembershipsResponse200]:
    """Reads all Training class memberships

     Reads all Training class memberships

    Args:
        ids (list[str] | Unset): Filter class memberships by their ids. Example: ['1'].
        training_class_id (str | Unset): Filter class memberships by the class they belong to.
            Example: 1.
        training_class_ids (list[str] | Unset): Filter class memberships by the classes they
            belong to. Example: ['1'].
        access_id (str | Unset): Filter class memberships by the participant's access id. Unlike
            employee_id this also matches non-employee participants. Example: 20.
        employee_id (str | Unset): Filter class memberships by the participant's employee id.
            Example: 20.
        training_id (str | Unset): Filter class memberships by the training of their class.
            Example: 1.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | GetApi20270101ResourcesTrainingsTrainingClassMembershipsResponse200]
    """

    kwargs = _get_kwargs(
        ids=ids,
        training_class_id=training_class_id,
        training_class_ids=training_class_ids,
        access_id=access_id,
        employee_id=employee_id,
        training_id=training_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    ids: list[str] | Unset = UNSET,
    training_class_id: str | Unset = UNSET,
    training_class_ids: list[str] | Unset = UNSET,
    access_id: str | Unset = UNSET,
    employee_id: str | Unset = UNSET,
    training_id: str | Unset = UNSET,
) -> ErrorResponse | GetApi20270101ResourcesTrainingsTrainingClassMembershipsResponse200 | None:
    """Reads all Training class memberships

     Reads all Training class memberships

    Args:
        ids (list[str] | Unset): Filter class memberships by their ids. Example: ['1'].
        training_class_id (str | Unset): Filter class memberships by the class they belong to.
            Example: 1.
        training_class_ids (list[str] | Unset): Filter class memberships by the classes they
            belong to. Example: ['1'].
        access_id (str | Unset): Filter class memberships by the participant's access id. Unlike
            employee_id this also matches non-employee participants. Example: 20.
        employee_id (str | Unset): Filter class memberships by the participant's employee id.
            Example: 20.
        training_id (str | Unset): Filter class memberships by the training of their class.
            Example: 1.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | GetApi20270101ResourcesTrainingsTrainingClassMembershipsResponse200
    """

    return sync_detailed(
        client=client,
        ids=ids,
        training_class_id=training_class_id,
        training_class_ids=training_class_ids,
        access_id=access_id,
        employee_id=employee_id,
        training_id=training_id,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    ids: list[str] | Unset = UNSET,
    training_class_id: str | Unset = UNSET,
    training_class_ids: list[str] | Unset = UNSET,
    access_id: str | Unset = UNSET,
    employee_id: str | Unset = UNSET,
    training_id: str | Unset = UNSET,
) -> Response[ErrorResponse | GetApi20270101ResourcesTrainingsTrainingClassMembershipsResponse200]:
    """Reads all Training class memberships

     Reads all Training class memberships

    Args:
        ids (list[str] | Unset): Filter class memberships by their ids. Example: ['1'].
        training_class_id (str | Unset): Filter class memberships by the class they belong to.
            Example: 1.
        training_class_ids (list[str] | Unset): Filter class memberships by the classes they
            belong to. Example: ['1'].
        access_id (str | Unset): Filter class memberships by the participant's access id. Unlike
            employee_id this also matches non-employee participants. Example: 20.
        employee_id (str | Unset): Filter class memberships by the participant's employee id.
            Example: 20.
        training_id (str | Unset): Filter class memberships by the training of their class.
            Example: 1.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | GetApi20270101ResourcesTrainingsTrainingClassMembershipsResponse200]
    """

    kwargs = _get_kwargs(
        ids=ids,
        training_class_id=training_class_id,
        training_class_ids=training_class_ids,
        access_id=access_id,
        employee_id=employee_id,
        training_id=training_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    ids: list[str] | Unset = UNSET,
    training_class_id: str | Unset = UNSET,
    training_class_ids: list[str] | Unset = UNSET,
    access_id: str | Unset = UNSET,
    employee_id: str | Unset = UNSET,
    training_id: str | Unset = UNSET,
) -> ErrorResponse | GetApi20270101ResourcesTrainingsTrainingClassMembershipsResponse200 | None:
    """Reads all Training class memberships

     Reads all Training class memberships

    Args:
        ids (list[str] | Unset): Filter class memberships by their ids. Example: ['1'].
        training_class_id (str | Unset): Filter class memberships by the class they belong to.
            Example: 1.
        training_class_ids (list[str] | Unset): Filter class memberships by the classes they
            belong to. Example: ['1'].
        access_id (str | Unset): Filter class memberships by the participant's access id. Unlike
            employee_id this also matches non-employee participants. Example: 20.
        employee_id (str | Unset): Filter class memberships by the participant's employee id.
            Example: 20.
        training_id (str | Unset): Filter class memberships by the training of their class.
            Example: 1.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | GetApi20270101ResourcesTrainingsTrainingClassMembershipsResponse200
    """

    return (
        await asyncio_detailed(
            client=client,
            ids=ids,
            training_class_id=training_class_id,
            training_class_ids=training_class_ids,
            access_id=access_id,
            employee_id=employee_id,
            training_id=training_id,
        )
    ).parsed
