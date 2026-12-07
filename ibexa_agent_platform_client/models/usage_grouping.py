from enum import StrEnum


class UsageGrouping(StrEnum):
    DAY = "DAY"
    MONTH = "MONTH"
    TOTAL = "TOTAL"
    YEAR = "YEAR"

    def __str__(self) -> str:
        return str(self.value)
