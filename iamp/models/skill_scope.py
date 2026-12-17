from enum import StrEnum


class SkillScope(StrEnum):
    ALL = "all"
    BRANCH = "branch"
    EXPLICIT = "explicit"
    NONE = "none"

    def __str__(self) -> str:
        return str(self.value)
