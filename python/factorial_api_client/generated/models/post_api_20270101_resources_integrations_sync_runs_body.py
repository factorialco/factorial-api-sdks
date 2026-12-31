from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.post_api_20270101_resources_integrations_sync_runs_body_syncable_type import (
    PostApi20270101ResourcesIntegrationsSyncRunsBodySyncableType,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.post_api_20270101_resources_integrations_sync_runs_body_parameters import (
        PostApi20270101ResourcesIntegrationsSyncRunsBodyParameters,
    )


T = TypeVar("T", bound="PostApi20270101ResourcesIntegrationsSyncRunsBody")


@_attrs_define
class PostApi20270101ResourcesIntegrationsSyncRunsBody:
    company_id: str | Unset = UNSET
    """ Identifier of the company the sync run belongs to. Optional: defaults to the company the credential is
    scoped to. """
    marketplace_integration_uuid: str | Unset = UNSET
    """ UUID of the marketplace integration to create a sync run for. Optional: defaults to the integration the
    OAuth credential belongs to. Sending a different one is rejected. """
    parameters: PostApi20270101ResourcesIntegrationsSyncRunsBodyParameters | Unset = UNSET
    """ What the run selects. Every field is optional here because which ones apply depends on `syncable_type`; an
    incomplete or foreign set answers 422 naming the field. `compensations/compensation` needs `payroll_run_id` and
    takes `legal_entity_ids`, `team_ids` and `workplace_ids`. `employee_updates/*` pushed as incidences needs
    `incidence_id` or `incidence_ids`. `employee_updates/*` exported as a file needs `start_date`, `end_date` and
    `export_type`, and takes `legal_entity_ids`. """
    syncable_type: PostApi20270101ResourcesIntegrationsSyncRunsBodySyncableType | Unset = UNSET
    """ What to send to the integration. Optional: omitted, the run is an inbound one that lets the integration
    decide what it pulls. Factorial runs it as the sync the matching page's sync button starts, so it shows on that
    page in Factorial. Open today: `compensations/compensation` (a payroll run's compensations),
    `employee_updates/leave`, `employee_updates/new_hire`, `employee_updates/termination`,
    `employee_updates/contract_change` (payroll incidences, or a payroll export file when the integration takes
    files) and `employee_updates/worked_time` (in a payroll export file). Any other type, or one the integration
    does not take, answers 422. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        company_id = self.company_id

        marketplace_integration_uuid = self.marketplace_integration_uuid

        parameters: dict[str, Any] | Unset = UNSET
        if not isinstance(self.parameters, Unset):
            parameters = self.parameters.to_dict()

        syncable_type: str | Unset = UNSET
        if not isinstance(self.syncable_type, Unset):
            syncable_type = self.syncable_type.value if self.syncable_type is not None else None

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if company_id is not UNSET:
            field_dict["company_id"] = company_id
        if marketplace_integration_uuid is not UNSET:
            field_dict["marketplace_integration_uuid"] = marketplace_integration_uuid
        if parameters is not UNSET:
            field_dict["parameters"] = parameters
        if syncable_type is not UNSET:
            field_dict["syncable_type"] = syncable_type

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.post_api_20270101_resources_integrations_sync_runs_body_parameters import (
            PostApi20270101ResourcesIntegrationsSyncRunsBodyParameters,
        )

        d = dict(src_dict)
        company_id = d.pop("company_id", UNSET)

        marketplace_integration_uuid = d.pop("marketplace_integration_uuid", UNSET)

        _parameters = d.pop("parameters", UNSET)
        parameters: PostApi20270101ResourcesIntegrationsSyncRunsBodyParameters | Unset
        if isinstance(_parameters, Unset):
            parameters = UNSET
        else:
            parameters = PostApi20270101ResourcesIntegrationsSyncRunsBodyParameters.from_dict(
                _parameters
            )

        _syncable_type = d.pop("syncable_type", UNSET)
        syncable_type: PostApi20270101ResourcesIntegrationsSyncRunsBodySyncableType | Unset
        if isinstance(_syncable_type, Unset):
            syncable_type = UNSET
        else:
            syncable_type = PostApi20270101ResourcesIntegrationsSyncRunsBodySyncableType(
                _syncable_type
            ) if _syncable_type is not None else None

        post_api_20270101_resources_integrations_sync_runs_body = cls(
            company_id=company_id,
            marketplace_integration_uuid=marketplace_integration_uuid,
            parameters=parameters,
            syncable_type=syncable_type,
        )

        post_api_20270101_resources_integrations_sync_runs_body.additional_properties = d
        return post_api_20270101_resources_integrations_sync_runs_body

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
