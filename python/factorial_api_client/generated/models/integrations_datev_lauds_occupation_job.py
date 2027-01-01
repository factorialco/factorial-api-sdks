from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.integrations_datev_lauds_occupation_job_mapping_type import (
    IntegrationsDatevLaudsOccupationJobMappingType,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="IntegrationsDatevLaudsOccupationJob")


@_attrs_define
class IntegrationsDatevLaudsOccupationJob:
    company_id: str
    """ The company the job belongs to. """
    key: str
    """ Stable identifier of the job, "role_uuid:<uuid>" or "role:<id>". """
    employee_count: int
    """ How many people currently hold the job, 0 for a catalog role nobody holds yet. """
    job_catalog_role_uuid: str | Unset = UNSET
    """ The job-tree role of the job. """
    job_catalog_role_id: str | Unset = UNSET
    """ The legacy catalog role of the job. """
    job_title: str | Unset = UNSET
    """ The job title shown for the job. """
    job_catalog_family_name: str | Unset = UNSET
    """ The family of the job's job-tree role, which tells apart roles of the same name. Empty for a legacy catalog
    role. """
    mapping_id: str | Unset = UNSET
    """ Identifier of the job's confirmed mapping, absent when it has none. """
    kldb_code: str | Unset = UNSET
    """ The confirmed five-digit KldB 2010 code. """
    berufsbenennung: str | Unset = UNSET
    """ The official wording of the confirmed code. """
    mapping_type: IntegrationsDatevLaudsOccupationJobMappingType | Unset = UNSET
    """ How the confirmed mapping was arrived at, suggested or manual. """
    confidence: float | Unset = UNSET
    """ What the suggester scored the confirmed code at. """
    suggested_kldb_code: str | Unset = UNSET
    """ The code the suggester proposes for an unmapped job. """
    suggested_berufsbenennung: str | Unset = UNSET
    """ The official wording of the proposed code. """
    suggested_confidence: float | Unset = UNSET
    """ What the suggester scored the proposed code at. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        company_id = self.company_id

        key = self.key

        employee_count = self.employee_count

        job_catalog_role_uuid = self.job_catalog_role_uuid

        job_catalog_role_id = self.job_catalog_role_id

        job_title = self.job_title

        job_catalog_family_name = self.job_catalog_family_name

        mapping_id = self.mapping_id

        kldb_code = self.kldb_code

        berufsbenennung = self.berufsbenennung

        mapping_type: str | Unset = UNSET
        if not isinstance(self.mapping_type, Unset):
            mapping_type = self.mapping_type.value if self.mapping_type is not None else None

        confidence = self.confidence

        suggested_kldb_code = self.suggested_kldb_code

        suggested_berufsbenennung = self.suggested_berufsbenennung

        suggested_confidence = self.suggested_confidence

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "company_id": company_id,
                "key": key,
                "employee_count": employee_count,
            }
        )
        if job_catalog_role_uuid is not UNSET:
            field_dict["job_catalog_role_uuid"] = job_catalog_role_uuid
        if job_catalog_role_id is not UNSET:
            field_dict["job_catalog_role_id"] = job_catalog_role_id
        if job_title is not UNSET:
            field_dict["job_title"] = job_title
        if job_catalog_family_name is not UNSET:
            field_dict["job_catalog_family_name"] = job_catalog_family_name
        if mapping_id is not UNSET:
            field_dict["mapping_id"] = mapping_id
        if kldb_code is not UNSET:
            field_dict["kldb_code"] = kldb_code
        if berufsbenennung is not UNSET:
            field_dict["berufsbenennung"] = berufsbenennung
        if mapping_type is not UNSET:
            field_dict["mapping_type"] = mapping_type
        if confidence is not UNSET:
            field_dict["confidence"] = confidence
        if suggested_kldb_code is not UNSET:
            field_dict["suggested_kldb_code"] = suggested_kldb_code
        if suggested_berufsbenennung is not UNSET:
            field_dict["suggested_berufsbenennung"] = suggested_berufsbenennung
        if suggested_confidence is not UNSET:
            field_dict["suggested_confidence"] = suggested_confidence

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        company_id = d.pop("company_id")

        key = d.pop("key")

        employee_count = d.pop("employee_count")

        job_catalog_role_uuid = d.pop("job_catalog_role_uuid", UNSET)

        job_catalog_role_id = d.pop("job_catalog_role_id", UNSET)

        job_title = d.pop("job_title", UNSET)

        job_catalog_family_name = d.pop("job_catalog_family_name", UNSET)

        mapping_id = d.pop("mapping_id", UNSET)

        kldb_code = d.pop("kldb_code", UNSET)

        berufsbenennung = d.pop("berufsbenennung", UNSET)

        _mapping_type = d.pop("mapping_type", UNSET)
        mapping_type: IntegrationsDatevLaudsOccupationJobMappingType | Unset
        if isinstance(_mapping_type, Unset):
            mapping_type = UNSET
        else:
            mapping_type = IntegrationsDatevLaudsOccupationJobMappingType(_mapping_type) if _mapping_type is not None else None

        confidence = d.pop("confidence", UNSET)

        suggested_kldb_code = d.pop("suggested_kldb_code", UNSET)

        suggested_berufsbenennung = d.pop("suggested_berufsbenennung", UNSET)

        suggested_confidence = d.pop("suggested_confidence", UNSET)

        integrations_datev_lauds_occupation_job = cls(
            company_id=company_id,
            key=key,
            employee_count=employee_count,
            job_catalog_role_uuid=job_catalog_role_uuid,
            job_catalog_role_id=job_catalog_role_id,
            job_title=job_title,
            job_catalog_family_name=job_catalog_family_name,
            mapping_id=mapping_id,
            kldb_code=kldb_code,
            berufsbenennung=berufsbenennung,
            mapping_type=mapping_type,
            confidence=confidence,
            suggested_kldb_code=suggested_kldb_code,
            suggested_berufsbenennung=suggested_berufsbenennung,
            suggested_confidence=suggested_confidence,
        )

        integrations_datev_lauds_occupation_job.additional_properties = d
        return integrations_datev_lauds_occupation_job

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
