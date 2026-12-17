from enum import StrEnum


class NodeType(StrEnum):
    DOCUMENT = "document"
    FOLDER = "folder"
    SKILL = "skill"

    def __str__(self) -> str:
        return str(self.value)
