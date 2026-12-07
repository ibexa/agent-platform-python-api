from enum import StrEnum


class PreferredLocale(StrEnum):
    DE_DE = "de-DE"
    EN_US = "en-US"
    ES_ES = "es-ES"
    FR_FR = "fr-FR"

    def __str__(self) -> str:
        return str(self.value)
