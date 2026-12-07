from enum import StrEnum


class KnowledgeNodeSortField(StrEnum):
    CITATIONS = "citations"
    NAME = "name"

    def __str__(self) -> str:
        return str(self.value)
