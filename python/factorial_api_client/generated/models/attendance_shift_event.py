from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AttendanceShiftEvent")


@_attrs_define
class AttendanceShiftEvent:
    shift_id: str
    """ Id of the shift that changed. """
    employee_id: str
    """ Id of the shift's employee. """
    changed_fields: list[str]
    """ Fields this change modified, among `clock_in`, `clock_out`, `observations` and `location_type`. Empty when
    it modified none of them. A listed field whose `previous_*` value is null was empty before the change. """
    event_type: str | Unset = UNSET
    """ What happened to the shift — one of `created`, `updated`, `deleted`, `clocked_in`, `clocked_out`. """
    author_employee_id: str | Unset = UNSET
    """ Id of the employee who made the change. When a company admin acted as another employee, it is the admin.
    Null when no employee made it, such as an automatic process, a request made with an API key, or Factorial
    support acting as a user. """
    recorded_at: str | Unset = UNSET
    """ When the change was recorded. """
    reference_date: str | Unset = UNSET
    """ The business day the shift is attributed to. """
    workable: bool | Unset = UNSET
    """ Whether the shift is worked time (true) or a break (false). """
    clock_in: str | Unset = UNSET
    """ Clock-in time after the change. """
    clock_out: str | Unset = UNSET
    """ Clock-out time after the change. """
    previous_clock_in: str | Unset = UNSET
    """ Clock-in time before the change. Null when the change didn't modify it, or when it was empty before. """
    previous_clock_out: str | Unset = UNSET
    """ Clock-out time before the change. Null when the change didn't modify it, or when it was empty before. """
    observations: str | Unset = UNSET
    """ Observations after the change. """
    previous_observations: str | Unset = UNSET
    """ Observations before the change. Null when the change didn't modify them, or when they were empty before. """
    location_type: str | Unset = UNSET
    """ Location type after the change — `office`, `work_from_home` or `business_trip`. """
    previous_location_type: str | Unset = UNSET
    """ Location type before the change. Null when the change didn't modify it, or when it was empty before. """
    in_source: str | Unset = UNSET
    """ How the clock-in was recorded, such as `desktop`, `mobile`, `api` or `system`. """
    out_source: str | Unset = UNSET
    """ How the clock-out was recorded, such as `desktop`, `mobile`, `api` or `system`. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        shift_id = self.shift_id

        employee_id = self.employee_id

        changed_fields = self.changed_fields

        event_type = self.event_type

        author_employee_id = self.author_employee_id

        recorded_at = self.recorded_at

        reference_date = self.reference_date

        workable = self.workable

        clock_in = self.clock_in

        clock_out = self.clock_out

        previous_clock_in = self.previous_clock_in

        previous_clock_out = self.previous_clock_out

        observations = self.observations

        previous_observations = self.previous_observations

        location_type = self.location_type

        previous_location_type = self.previous_location_type

        in_source = self.in_source

        out_source = self.out_source

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "shift_id": shift_id,
                "employee_id": employee_id,
                "changed_fields": changed_fields,
            }
        )
        if event_type is not UNSET:
            field_dict["event_type"] = event_type
        if author_employee_id is not UNSET:
            field_dict["author_employee_id"] = author_employee_id
        if recorded_at is not UNSET:
            field_dict["recorded_at"] = recorded_at
        if reference_date is not UNSET:
            field_dict["reference_date"] = reference_date
        if workable is not UNSET:
            field_dict["workable"] = workable
        if clock_in is not UNSET:
            field_dict["clock_in"] = clock_in
        if clock_out is not UNSET:
            field_dict["clock_out"] = clock_out
        if previous_clock_in is not UNSET:
            field_dict["previous_clock_in"] = previous_clock_in
        if previous_clock_out is not UNSET:
            field_dict["previous_clock_out"] = previous_clock_out
        if observations is not UNSET:
            field_dict["observations"] = observations
        if previous_observations is not UNSET:
            field_dict["previous_observations"] = previous_observations
        if location_type is not UNSET:
            field_dict["location_type"] = location_type
        if previous_location_type is not UNSET:
            field_dict["previous_location_type"] = previous_location_type
        if in_source is not UNSET:
            field_dict["in_source"] = in_source
        if out_source is not UNSET:
            field_dict["out_source"] = out_source

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        shift_id = d.pop("shift_id")

        employee_id = d.pop("employee_id")

        changed_fields = cast(list[str], d.pop("changed_fields"))

        event_type = d.pop("event_type", UNSET)

        author_employee_id = d.pop("author_employee_id", UNSET)

        recorded_at = d.pop("recorded_at", UNSET)

        reference_date = d.pop("reference_date", UNSET)

        workable = d.pop("workable", UNSET)

        clock_in = d.pop("clock_in", UNSET)

        clock_out = d.pop("clock_out", UNSET)

        previous_clock_in = d.pop("previous_clock_in", UNSET)

        previous_clock_out = d.pop("previous_clock_out", UNSET)

        observations = d.pop("observations", UNSET)

        previous_observations = d.pop("previous_observations", UNSET)

        location_type = d.pop("location_type", UNSET)

        previous_location_type = d.pop("previous_location_type", UNSET)

        in_source = d.pop("in_source", UNSET)

        out_source = d.pop("out_source", UNSET)

        attendance_shift_event = cls(
            shift_id=shift_id,
            employee_id=employee_id,
            changed_fields=changed_fields,
            event_type=event_type,
            author_employee_id=author_employee_id,
            recorded_at=recorded_at,
            reference_date=reference_date,
            workable=workable,
            clock_in=clock_in,
            clock_out=clock_out,
            previous_clock_in=previous_clock_in,
            previous_clock_out=previous_clock_out,
            observations=observations,
            previous_observations=previous_observations,
            location_type=location_type,
            previous_location_type=previous_location_type,
            in_source=in_source,
            out_source=out_source,
        )

        attendance_shift_event.additional_properties = d
        return attendance_shift_event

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
