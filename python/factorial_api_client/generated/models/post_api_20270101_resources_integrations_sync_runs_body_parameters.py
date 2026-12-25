from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.post_api_20270101_resources_integrations_sync_runs_body_parameters_export_type import (
    PostApi20270101ResourcesIntegrationsSyncRunsBodyParametersExportType,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="PostApi20270101ResourcesIntegrationsSyncRunsBodyParameters")


@_attrs_define
class PostApi20270101ResourcesIntegrationsSyncRunsBodyParameters:
    """What the run selects. Every field is optional here because which ones apply depends on `syncable_type`; an
    incomplete or foreign set answers 422 naming the field. `compensations/compensation` needs `payroll_run_id` and
    takes `legal_entity_ids`, `team_ids` and `workplace_ids`. `employee_updates/*` pushed as incidences needs
    `incidence_id` or `incidence_ids`. `employee_updates/*` exported as a file needs `start_date`, `end_date` and
    `export_type`, and takes `legal_entity_ids`.

    """

    payroll_run_id: str | Unset = UNSET
    """ The payroll run to sync, as returned by GET /resources/compensations/payroll_runs. """
    legal_entity_ids: list[str] | Unset = UNSET
    """ Narrows the run to these legal entities, as returned by GET /resources/companies/legal_entities. Omit for
    the whole company. """
    team_ids: list[str] | Unset = UNSET
    """ Narrows a compensations run to employees in these teams, as returned by GET /resources/teams/teams. Omit for
    every team. """
    workplace_ids: list[str] | Unset = UNSET
    """ Narrows a compensations run to employees in these workplaces, as returned by GET
    /resources/locations/locations. Omit for every workplace. """
    incidence_id: str | Unset = UNSET
    """ The payroll incidence to push. Send one this way for the run to show on that incidence's page in Factorial.
    """
    incidence_ids: list[str] | Unset = UNSET
    """ Several payroll incidences pushed in one run. """
    start_date: str | Unset = UNSET
    """ First day of the period to export, an ISO-8601 date (e.g. "2026-10-01"). """
    end_date: str | Unset = UNSET
    """ Last day of the period to export, an ISO-8601 date (e.g. "2026-10-31"). """
    export_type: PostApi20270101ResourcesIntegrationsSyncRunsBodyParametersExportType | Unset = (
        UNSET
    )
    """ What the export covers: `leaves`, or `time` for leaves and worked time. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        payroll_run_id = self.payroll_run_id

        legal_entity_ids: list[str] | Unset = UNSET
        if not isinstance(self.legal_entity_ids, Unset):
            legal_entity_ids = self.legal_entity_ids

        team_ids: list[str] | Unset = UNSET
        if not isinstance(self.team_ids, Unset):
            team_ids = self.team_ids

        workplace_ids: list[str] | Unset = UNSET
        if not isinstance(self.workplace_ids, Unset):
            workplace_ids = self.workplace_ids

        incidence_id = self.incidence_id

        incidence_ids: list[str] | Unset = UNSET
        if not isinstance(self.incidence_ids, Unset):
            incidence_ids = self.incidence_ids

        start_date = self.start_date

        end_date = self.end_date

        export_type: str | Unset = UNSET
        if not isinstance(self.export_type, Unset):
            export_type = self.export_type.value if self.export_type is not None else None

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if payroll_run_id is not UNSET:
            field_dict["payroll_run_id"] = payroll_run_id
        if legal_entity_ids is not UNSET:
            field_dict["legal_entity_ids"] = legal_entity_ids
        if team_ids is not UNSET:
            field_dict["team_ids"] = team_ids
        if workplace_ids is not UNSET:
            field_dict["workplace_ids"] = workplace_ids
        if incidence_id is not UNSET:
            field_dict["incidence_id"] = incidence_id
        if incidence_ids is not UNSET:
            field_dict["incidence_ids"] = incidence_ids
        if start_date is not UNSET:
            field_dict["start_date"] = start_date
        if end_date is not UNSET:
            field_dict["end_date"] = end_date
        if export_type is not UNSET:
            field_dict["export_type"] = export_type

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        payroll_run_id = d.pop("payroll_run_id", UNSET)

        legal_entity_ids = cast(list[str], d.pop("legal_entity_ids", UNSET))

        team_ids = cast(list[str], d.pop("team_ids", UNSET))

        workplace_ids = cast(list[str], d.pop("workplace_ids", UNSET))

        incidence_id = d.pop("incidence_id", UNSET)

        incidence_ids = cast(list[str], d.pop("incidence_ids", UNSET))

        start_date = d.pop("start_date", UNSET)

        end_date = d.pop("end_date", UNSET)

        _export_type = d.pop("export_type", UNSET)
        export_type: PostApi20270101ResourcesIntegrationsSyncRunsBodyParametersExportType | Unset
        if isinstance(_export_type, Unset):
            export_type = UNSET
        else:
            export_type = PostApi20270101ResourcesIntegrationsSyncRunsBodyParametersExportType(
                _export_type
            ) if _export_type is not None else None

        post_api_20270101_resources_integrations_sync_runs_body_parameters = cls(
            payroll_run_id=payroll_run_id,
            legal_entity_ids=legal_entity_ids,
            team_ids=team_ids,
            workplace_ids=workplace_ids,
            incidence_id=incidence_id,
            incidence_ids=incidence_ids,
            start_date=start_date,
            end_date=end_date,
            export_type=export_type,
        )

        post_api_20270101_resources_integrations_sync_runs_body_parameters.additional_properties = d
        return post_api_20270101_resources_integrations_sync_runs_body_parameters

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
