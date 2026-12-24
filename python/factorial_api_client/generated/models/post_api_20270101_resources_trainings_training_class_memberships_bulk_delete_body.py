from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="PostApi20270101ResourcesTrainingsTrainingClassMembershipsBulkDeleteBody")


@_attrs_define
class PostApi20270101ResourcesTrainingsTrainingClassMembershipsBulkDeleteBody:
    ids: list[str]
    """ Ids of the class memberships to remove. """
    training_class_id: str
    """ Id of the class the memberships belong to. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        ids = self.ids

        training_class_id = self.training_class_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "ids": ids,
                "training_class_id": training_class_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        ids = cast(list[str], d.pop("ids"))

        training_class_id = d.pop("training_class_id")

        post_api_20270101_resources_trainings_training_class_memberships_bulk_delete_body = cls(
            ids=ids,
            training_class_id=training_class_id,
        )

        post_api_20270101_resources_trainings_training_class_memberships_bulk_delete_body.additional_properties = d
        return post_api_20270101_resources_trainings_training_class_memberships_bulk_delete_body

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
