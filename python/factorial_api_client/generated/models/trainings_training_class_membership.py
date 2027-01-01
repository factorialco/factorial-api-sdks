from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="TrainingsTrainingClassMembership")


@_attrs_define
class TrainingsTrainingClassMembership:
    id: str
    """ Unique identifier of the class membership. """
    training_class_id: str
    """ Id of the class the participant belongs to. """
    access_id: str
    """ Access id of the participant. """
    status: str | Unset = UNSET
    """ Status of this participant in this class, resolved per round. Null until the first recalculation writes it.
    """
    completed_at: str | Unset = UNSET
    """ Date the participant completed this class. Null while the class is not completed. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        training_class_id = self.training_class_id

        access_id = self.access_id

        status = self.status

        completed_at = self.completed_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "training_class_id": training_class_id,
                "access_id": access_id,
            }
        )
        if status is not UNSET:
            field_dict["status"] = status
        if completed_at is not UNSET:
            field_dict["completed_at"] = completed_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        training_class_id = d.pop("training_class_id")

        access_id = d.pop("access_id")

        status = d.pop("status", UNSET)

        completed_at = d.pop("completed_at", UNSET)

        trainings_training_class_membership = cls(
            id=id,
            training_class_id=training_class_id,
            access_id=access_id,
            status=status,
            completed_at=completed_at,
        )

        trainings_training_class_membership.additional_properties = d
        return trainings_training_class_membership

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
