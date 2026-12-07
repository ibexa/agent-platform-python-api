from enum import StrEnum


class EvaluationOutcome(StrEnum):
    FAILED = "failed"
    NOT_EVALUATED = "not_evaluated"
    PASSED = "passed"

    def __str__(self) -> str:
        return str(self.value)
