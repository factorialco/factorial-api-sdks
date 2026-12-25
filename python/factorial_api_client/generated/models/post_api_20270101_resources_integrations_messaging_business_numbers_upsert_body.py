from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="PostApi20270101ResourcesIntegrationsMessagingBusinessNumbersUpsertBody")


@_attrs_define
class PostApi20270101ResourcesIntegrationsMessagingBusinessNumbersUpsertBody:
    phone: str
    """ The number in international format with its country code, with or without a leading +. Spaces, dashes, dots,
    brackets and a (0) trunk prefix are accepted and stored as digits only; any other character, a leading 0 or a
    length no country uses is refused. """
    external_number_id: str
    """ Id the channel assigned to the number. Must not be blank, 64 characters at most. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        phone = self.phone

        external_number_id = self.external_number_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "phone": phone,
                "external_number_id": external_number_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        phone = d.pop("phone")

        external_number_id = d.pop("external_number_id")

        post_api_20270101_resources_integrations_messaging_business_numbers_upsert_body = cls(
            phone=phone,
            external_number_id=external_number_id,
        )

        post_api_20270101_resources_integrations_messaging_business_numbers_upsert_body.additional_properties = d
        return post_api_20270101_resources_integrations_messaging_business_numbers_upsert_body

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
