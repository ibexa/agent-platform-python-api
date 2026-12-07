from enum import StrEnum


class ExecutionStatus(StrEnum):
    CANCELED = "CANCELED"
    FAILURE = "FAILURE"
    PENDING = "PENDING"
    STARTED = "STARTED"
    SUCCESS = "SUCCESS"

    def __str__(self) -> str:
        return str(self.value)
