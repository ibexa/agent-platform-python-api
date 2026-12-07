from enum import StrEnum


class ImageBlockSize(StrEnum):
    FULL = "full"
    LG = "lg"
    MD = "md"
    SM = "sm"

    def __str__(self) -> str:
        return str(self.value)
