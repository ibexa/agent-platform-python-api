from enum import StrEnum


class ReportStatus(StrEnum):
    DRAFT = "DRAFT"
    IN_REVIEW = "IN_REVIEW"
    PUBLISHED = "PUBLISHED"

    def __str__(self) -> str:
        return str(self.value)
