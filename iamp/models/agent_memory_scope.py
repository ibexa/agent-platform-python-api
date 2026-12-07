from enum import StrEnum


class AgentMemoryScope(StrEnum):
    NONE = "none"
    ORGANISATION = "organisation"
    USER = "user"

    def __str__(self) -> str:
        return str(self.value)
