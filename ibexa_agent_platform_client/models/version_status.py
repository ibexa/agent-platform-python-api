from enum import StrEnum


class VersionStatus(StrEnum):
    ARCHIVED = "archived"
    DRAFT = "draft"
    PUBLISHED = "published"
    PUBLISHING = "publishing"

    def __str__(self) -> str:
        return str(self.value)
