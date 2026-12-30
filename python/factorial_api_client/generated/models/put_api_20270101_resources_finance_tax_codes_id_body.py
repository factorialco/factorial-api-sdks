from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PutApi20270101ResourcesFinanceTaxCodesIdBody")


@_attrs_define
class PutApi20270101ResourcesFinanceTaxCodesIdBody:
    id: str
    """ The id of the tax code. """
    name: str | Unset = UNSET
    """ The name of the tax code, as the ERP names it. """
    description: str | Unset = UNSET
    """ The description of the tax code, as the ERP describes it. """
    external_url: str | Unset = UNSET
    """ The address of the tax code's record in the ERP. """
    tax_type_id: str | Unset = UNSET
    """ The identifier of the TaxType the code belongs to. """
    tax_rate_id: str | Unset = UNSET
    """ The identifier of the TaxRate the code carries. Its TaxType must be the code's. """
    deductible: bool | Unset = UNSET
    """ Whether the tax is deductible. """
    active: bool | Unset = UNSET
    """ Whether the code can be used. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        description = self.description

        external_url = self.external_url

        tax_type_id = self.tax_type_id

        tax_rate_id = self.tax_rate_id

        deductible = self.deductible

        active = self.active

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
            }
        )
        if name is not UNSET:
            field_dict["name"] = name
        if description is not UNSET:
            field_dict["description"] = description
        if external_url is not UNSET:
            field_dict["external_url"] = external_url
        if tax_type_id is not UNSET:
            field_dict["tax_type_id"] = tax_type_id
        if tax_rate_id is not UNSET:
            field_dict["tax_rate_id"] = tax_rate_id
        if deductible is not UNSET:
            field_dict["deductible"] = deductible
        if active is not UNSET:
            field_dict["active"] = active

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name", UNSET)

        description = d.pop("description", UNSET)

        external_url = d.pop("external_url", UNSET)

        tax_type_id = d.pop("tax_type_id", UNSET)

        tax_rate_id = d.pop("tax_rate_id", UNSET)

        deductible = d.pop("deductible", UNSET)

        active = d.pop("active", UNSET)

        put_api_20270101_resources_finance_tax_codes_id_body = cls(
            id=id,
            name=name,
            description=description,
            external_url=external_url,
            tax_type_id=tax_type_id,
            tax_rate_id=tax_rate_id,
            deductible=deductible,
            active=active,
        )

        put_api_20270101_resources_finance_tax_codes_id_body.additional_properties = d
        return put_api_20270101_resources_finance_tax_codes_id_body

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
