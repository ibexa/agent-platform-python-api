from enum import StrEnum


class KnowledgeBaseScope(StrEnum):
    ALL = "all"
    BRANCH = "branch"
    NONE = "none"

    def __str__(self) -> str:
        return str(self.value)
