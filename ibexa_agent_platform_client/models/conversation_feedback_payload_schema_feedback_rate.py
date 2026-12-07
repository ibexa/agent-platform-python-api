from enum import IntEnum


class ConversationFeedbackPayloadSchemaFeedbackRate(IntEnum):
    VALUE_NEGATIVE_1 = -1
    VALUE_1 = 1

    def __str__(self) -> str:
        return str(self.value)
