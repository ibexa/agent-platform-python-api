from enum import StrEnum


class EvaluationTargetType(StrEnum):
    CONVERSATION = "conversation"
    EXECUTION = "execution"
    MESSAGE = "message"

    def __str__(self) -> str:
        return str(self.value)
