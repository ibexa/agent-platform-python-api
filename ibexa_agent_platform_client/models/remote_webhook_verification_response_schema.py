from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.remote_webhook_check_status import RemoteWebhookCheckStatus

T = TypeVar("T", bound="RemoteWebhookVerificationResponseSchema")


@_attrs_define
class RemoteWebhookVerificationResponseSchema:
    """The state of a remote trigger's webhook in the 3rd-party system.

    Attributes:
        status (RemoteWebhookCheckStatus): A trigger's webhook as the 3rd-party system reports it.
    """

    status: RemoteWebhookCheckStatus
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        status = self.status.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "status": status,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        status = RemoteWebhookCheckStatus(d.pop("status"))

        remote_webhook_verification_response_schema = cls(
            status=status,
        )

        remote_webhook_verification_response_schema.additional_properties = d
        return remote_webhook_verification_response_schema

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
