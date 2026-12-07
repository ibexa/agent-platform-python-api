from enum import StrEnum


class ContextWindowStrategy(StrEnum):
    CONTEXT_EDITING = "context_editing"
    STOP = "stop"
    SUMMARIZATION = "summarization"

    def __str__(self) -> str:
        return str(self.value)
