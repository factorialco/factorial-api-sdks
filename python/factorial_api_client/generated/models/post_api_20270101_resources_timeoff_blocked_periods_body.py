from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.post_api_20270101_resources_timeoff_blocked_periods_body_time_periods_attributes_item import (
        PostApi20270101ResourcesTimeoffBlockedPeriodsBodyTimePeriodsAttributesItem,
    )


T = TypeVar("T", bound="PostApi20270101ResourcesTimeoffBlockedPeriodsBody")


@_attrs_define
class PostApi20270101ResourcesTimeoffBlockedPeriodsBody:
    company_id: str
    """ The company id """
    name: str
    """ Name of the blocked period. """
    leave_type_ids: list[str]
    """ An array of leave type identifiers for which employees can not request timeoff """
    time_periods_attributes: (
        list[PostApi20270101ResourcesTimeoffBlockedPeriodsBodyTimePeriodsAttributesItem] | Unset
    ) = UNSET
    """ The periods during which employees can not request time off. """
    strategy: str | Unset = UNSET
    """ Type of access group. Everyone when omitted """
    members: list[str] | Unset = UNSET
    """ List of employees manually selected """
    team_ids: list[str] | Unset = UNSET
    """ List of team identifiers which the selected employees belong to """
    location_ids: list[str] | Unset = UNSET
    """ List of locations workplace identifiers where the employees are located """
    legal_entity_ids: list[str] | Unset = UNSET
    """ List of legal entity identifiers which the selected employees belong to """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        company_id = self.company_id

        name = self.name

        leave_type_ids = self.leave_type_ids

        time_periods_attributes: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.time_periods_attributes, Unset):
            time_periods_attributes = []
            for time_periods_attributes_item_data in self.time_periods_attributes:
                time_periods_attributes_item = time_periods_attributes_item_data.to_dict()
                time_periods_attributes.append(time_periods_attributes_item)

        strategy = self.strategy

        members: list[str] | Unset = UNSET
        if not isinstance(self.members, Unset):
            members = self.members

        team_ids: list[str] | Unset = UNSET
        if not isinstance(self.team_ids, Unset):
            team_ids = self.team_ids

        location_ids: list[str] | Unset = UNSET
        if not isinstance(self.location_ids, Unset):
            location_ids = self.location_ids

        legal_entity_ids: list[str] | Unset = UNSET
        if not isinstance(self.legal_entity_ids, Unset):
            legal_entity_ids = self.legal_entity_ids

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "company_id": company_id,
                "name": name,
                "leave_type_ids": leave_type_ids,
            }
        )
        if time_periods_attributes is not UNSET:
            field_dict["time_periods_attributes"] = time_periods_attributes
        if strategy is not UNSET:
            field_dict["strategy"] = strategy
        if members is not UNSET:
            field_dict["members"] = members
        if team_ids is not UNSET:
            field_dict["team_ids"] = team_ids
        if location_ids is not UNSET:
            field_dict["location_ids"] = location_ids
        if legal_entity_ids is not UNSET:
            field_dict["legal_entity_ids"] = legal_entity_ids

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.post_api_20270101_resources_timeoff_blocked_periods_body_time_periods_attributes_item import (
            PostApi20270101ResourcesTimeoffBlockedPeriodsBodyTimePeriodsAttributesItem,
        )

        d = dict(src_dict)
        company_id = d.pop("company_id")

        name = d.pop("name")

        leave_type_ids = cast(list[str], d.pop("leave_type_ids"))

        _time_periods_attributes = d.pop("time_periods_attributes", UNSET)
        time_periods_attributes: (
            list[PostApi20270101ResourcesTimeoffBlockedPeriodsBodyTimePeriodsAttributesItem] | Unset
        ) = UNSET
        if _time_periods_attributes is not UNSET:
            time_periods_attributes = []
            for time_periods_attributes_item_data in _time_periods_attributes:
                time_periods_attributes_item = PostApi20270101ResourcesTimeoffBlockedPeriodsBodyTimePeriodsAttributesItem.from_dict(
                    time_periods_attributes_item_data
                )

                time_periods_attributes.append(time_periods_attributes_item)

        strategy = d.pop("strategy", UNSET)

        members = cast(list[str], d.pop("members", UNSET))

        team_ids = cast(list[str], d.pop("team_ids", UNSET))

        location_ids = cast(list[str], d.pop("location_ids", UNSET))

        legal_entity_ids = cast(list[str], d.pop("legal_entity_ids", UNSET))

        post_api_20270101_resources_timeoff_blocked_periods_body = cls(
            company_id=company_id,
            name=name,
            leave_type_ids=leave_type_ids,
            time_periods_attributes=time_periods_attributes,
            strategy=strategy,
            members=members,
            team_ids=team_ids,
            location_ids=location_ids,
            legal_entity_ids=legal_entity_ids,
        )

        post_api_20270101_resources_timeoff_blocked_periods_body.additional_properties = d
        return post_api_20270101_resources_timeoff_blocked_periods_body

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
