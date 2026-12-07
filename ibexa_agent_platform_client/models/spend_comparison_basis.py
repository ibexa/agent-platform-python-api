from enum import StrEnum


class SpendComparisonBasis(StrEnum):
    PRECEDING_PERIOD = "PRECEDING_PERIOD"
    PREVIOUS_MONTH = "PREVIOUS_MONTH"

    def __str__(self) -> str:
        return str(self.value)
