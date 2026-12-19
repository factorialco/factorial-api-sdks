from enum import Enum


class AttendanceExtraHoursSettlementDestination(str, Enum):
    BANK = "bank"
    PAYROLL = "payroll"
    TIMEOFF = "timeoff"

    def __str__(self) -> str:
        return str(self.value)
