from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.attendance_extra_hours_settlement_destination import (
    AttendanceExtraHoursSettlementDestination,
)

T = TypeVar("T", bound="AttendanceExtraHoursSettlement")


@_attrs_define
class AttendanceExtraHoursSettlement:
    id: str
    """ Identifier made of the employee, the date, the destination, the category and the rate. """
    employee_id: str
    """ Employee the minutes belong to. """
    date: str
    """ Day the rule settled, the last day of the overtime period. With a daily period it is the day the extra
    minutes were worked. """
    category_id: str
    """ Time range category of the extra hours rule. Its split categories
    (time_settings.split_custom_time_range_category) carry the payroll codes. """
    category_name: str
    """ Name of the rule's time range category. """
    destination: AttendanceExtraHoursSettlementDestination
    """ Where the minutes went. bank is the bank of hours, payroll is paid through payroll and timeoff is time off.
    """
    minutes: float
    """ Minutes the rule booked in the destination. The bank and time off book them after the rule's rate; payroll
    books the worked minutes and its rate applies in payroll. What the destination does afterwards is not
    subtracted, such as minutes over the bank of hours or time off cap, time off taken or compensations. """
    worked_minutes: float
    """ Extra minutes worked that the rule took, before its rate. """
    raw_minutes_in_cents: int
    """ Worked side of the rule's rate. The rate is equivalent_minutes_in_cents divided by raw_minutes_in_cents. """
    equivalent_minutes_in_cents: int
    """ Credited side of the rule's rate. 6600 over a raw_minutes_in_cents of 6000 means each worked minute credits
    1.1 minutes. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        employee_id = self.employee_id

        date = self.date

        category_id = self.category_id

        category_name = self.category_name

        destination = self.destination.value

        minutes = self.minutes

        worked_minutes = self.worked_minutes

        raw_minutes_in_cents = self.raw_minutes_in_cents

        equivalent_minutes_in_cents = self.equivalent_minutes_in_cents

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "employee_id": employee_id,
                "date": date,
                "category_id": category_id,
                "category_name": category_name,
                "destination": destination,
                "minutes": minutes,
                "worked_minutes": worked_minutes,
                "raw_minutes_in_cents": raw_minutes_in_cents,
                "equivalent_minutes_in_cents": equivalent_minutes_in_cents,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        employee_id = d.pop("employee_id")

        date = d.pop("date")

        category_id = d.pop("category_id")

        category_name = d.pop("category_name")

        destination = AttendanceExtraHoursSettlementDestination(d.pop("destination"))

        minutes = d.pop("minutes")

        worked_minutes = d.pop("worked_minutes")

        raw_minutes_in_cents = d.pop("raw_minutes_in_cents")

        equivalent_minutes_in_cents = d.pop("equivalent_minutes_in_cents")

        attendance_extra_hours_settlement = cls(
            id=id,
            employee_id=employee_id,
            date=date,
            category_id=category_id,
            category_name=category_name,
            destination=destination,
            minutes=minutes,
            worked_minutes=worked_minutes,
            raw_minutes_in_cents=raw_minutes_in_cents,
            equivalent_minutes_in_cents=equivalent_minutes_in_cents,
        )

        attendance_extra_hours_settlement.additional_properties = d
        return attendance_extra_hours_settlement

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
