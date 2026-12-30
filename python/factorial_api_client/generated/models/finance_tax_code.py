from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.finance_tax_code_source import FinanceTaxCodeSource
from ..types import UNSET, Unset

T = TypeVar("T", bound="FinanceTaxCode")


@_attrs_define
class FinanceTaxCode:
    id: str
    """ Factorial id """
    name: str
    """ The name of the tax code, as the ERP names it. """
    tax_type_id: str
    """ The identifier of the TaxType the code belongs to. """
    tax_rate_id: str
    """ The identifier of the TaxRate the code carries. """
    rate: float
    """ The rate of the code's TaxRate, between -1 and 1. """
    deductible: bool
    """ Whether the tax is deductible. """
    source: FinanceTaxCodeSource
    """ The source of the tax code (custom, integration). """
    active: bool
    """ Whether the code can be used. """
    updated_at: str
    """ Last update date of the tax code. """
    description: str | Unset = UNSET
    """ The description of the tax code, as the ERP describes it. """
    external_url: str | Unset = UNSET
    """ The address of the tax code's record in the ERP. """
    country_code: str | Unset = UNSET
    """ The country code of the code's TaxType. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        tax_type_id = self.tax_type_id

        tax_rate_id = self.tax_rate_id

        rate = self.rate

        deductible = self.deductible

        source = self.source.value

        active = self.active

        updated_at = self.updated_at

        description = self.description

        external_url = self.external_url

        country_code = self.country_code

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "name": name,
                "tax_type_id": tax_type_id,
                "tax_rate_id": tax_rate_id,
                "rate": rate,
                "deductible": deductible,
                "source": source,
                "active": active,
                "updated_at": updated_at,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if external_url is not UNSET:
            field_dict["external_url"] = external_url
        if country_code is not UNSET:
            field_dict["country_code"] = country_code

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

        tax_type_id = d.pop("tax_type_id")

        tax_rate_id = d.pop("tax_rate_id")

        rate = d.pop("rate")

        deductible = d.pop("deductible")

        source = FinanceTaxCodeSource(d.pop("source"))

        active = d.pop("active")

        updated_at = d.pop("updated_at")

        description = d.pop("description", UNSET)

        external_url = d.pop("external_url", UNSET)

        country_code = d.pop("country_code", UNSET)

        finance_tax_code = cls(
            id=id,
            name=name,
            tax_type_id=tax_type_id,
            tax_rate_id=tax_rate_id,
            rate=rate,
            deductible=deductible,
            source=source,
            active=active,
            updated_at=updated_at,
            description=description,
            external_url=external_url,
            country_code=country_code,
        )

        finance_tax_code.additional_properties = d
        return finance_tax_code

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
