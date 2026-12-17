from enum import StrEnum


class IdentitySource(StrEnum):
    KEYCLOAK = "keycloak"
    LOCAL = "local"

    def __str__(self) -> str:
        return str(self.value)
