from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="IntegrationsMessagingBusinessNumber")


@_attrs_define
class IntegrationsMessagingBusinessNumber:
    id: str
    """ Identifier of the business number """
    company_id: str
    """ Identifier of the company """
    phone: str
    """ The connected number as digits only, country code included """
    external_number_id: str
    """ Id the channel assigned to the number """
    created_at: str
    """ When the number was stored """
    updated_at: str
    """ When the number was last updated """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        company_id = self.company_id

        phone = self.phone

        external_number_id = self.external_number_id

        created_at = self.created_at

        updated_at = self.updated_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "company_id": company_id,
                "phone": phone,
                "external_number_id": external_number_id,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        company_id = d.pop("company_id")

        phone = d.pop("phone")

        external_number_id = d.pop("external_number_id")

        created_at = d.pop("created_at")

        updated_at = d.pop("updated_at")

        integrations_messaging_business_number = cls(
            id=id,
            company_id=company_id,
            phone=phone,
            external_number_id=external_number_id,
            created_at=created_at,
            updated_at=updated_at,
        )

        integrations_messaging_business_number.additional_properties = d
        return integrations_messaging_business_number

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
