from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PostApi20270101ResourcesTrainingsTrainingClassMembershipsBulkCreateBody")


@_attrs_define
class PostApi20270101ResourcesTrainingsTrainingClassMembershipsBulkCreateBody:
    training_class_ids: list[str] | Unset = UNSET
    """ Ids of the classes to add the participants to. """
    training_class_id: str | Unset = UNSET
    """ Id of the class to add the participants to. Ignored when training_class_ids is given. """
    access_ids: list[str] | Unset = UNSET
    """ Access ids of the participants to add. """
    employee_ids: list[str] | Unset = UNSET
    """ Employee ids of the participants to add. Ignored when access_ids is given. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        training_class_ids: list[str] | Unset = UNSET
        if not isinstance(self.training_class_ids, Unset):
            training_class_ids = self.training_class_ids

        training_class_id = self.training_class_id

        access_ids: list[str] | Unset = UNSET
        if not isinstance(self.access_ids, Unset):
            access_ids = self.access_ids

        employee_ids: list[str] | Unset = UNSET
        if not isinstance(self.employee_ids, Unset):
            employee_ids = self.employee_ids

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if training_class_ids is not UNSET:
            field_dict["training_class_ids"] = training_class_ids
        if training_class_id is not UNSET:
            field_dict["training_class_id"] = training_class_id
        if access_ids is not UNSET:
            field_dict["access_ids"] = access_ids
        if employee_ids is not UNSET:
            field_dict["employee_ids"] = employee_ids

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        training_class_ids = cast(list[str], d.pop("training_class_ids", UNSET))

        training_class_id = d.pop("training_class_id", UNSET)

        access_ids = cast(list[str], d.pop("access_ids", UNSET))

        employee_ids = cast(list[str], d.pop("employee_ids", UNSET))

        post_api_20270101_resources_trainings_training_class_memberships_bulk_create_body = cls(
            training_class_ids=training_class_ids,
            training_class_id=training_class_id,
            access_ids=access_ids,
            employee_ids=employee_ids,
        )

        post_api_20270101_resources_trainings_training_class_memberships_bulk_create_body.additional_properties = d
        return post_api_20270101_resources_trainings_training_class_memberships_bulk_create_body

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
