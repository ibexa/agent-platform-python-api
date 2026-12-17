from enum import StrEnum


class TriggerType(StrEnum):
    MANUAL = "MANUAL"
    PLATFORM = "PLATFORM"
    REMOTE = "REMOTE"
    SCHEDULER = "SCHEDULER"
    UNKNOWN = "UNKNOWN"
    WEBHOOK = "WEBHOOK"

    def __str__(self) -> str:
        return str(self.value)
