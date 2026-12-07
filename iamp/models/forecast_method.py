from enum import StrEnum


class ForecastMethod(StrEnum):
    LINEAR = "LINEAR"
    SEASONALITY = "SEASONALITY"

    def __str__(self) -> str:
        return str(self.value)
