from enum import StrEnum


class TraceStepType(StrEnum):
    DELEGATION = "delegation"
    INPUT = "input"
    MODEL_CALL = "model_call"
    RESPONSE = "response"
    SKILL_ATTACHMENT = "skill_attachment"
    SKILL_LOAD = "skill_load"
    SUMMARY = "summary"
    TOOL_CALL = "tool_call"

    def __str__(self) -> str:
        return str(self.value)
