from enum import StrEnum


class ResponseFormat(StrEnum):
    JSON = "JSON"
    TEXT = "TEXT"

    def __str__(self) -> str:
        return str(self.value)
