from __future__ import annotations

from collections.abc import Mapping
from typing import (
    Any,
    Literal,
    TypeVar,
    cast,
)

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="RemoteSourceWebhookResponseSchema")


@_attrs_define
class RemoteSourceWebhookResponseSchema:
    """The delivery was received; what each trigger did is in its delivery log.

    Attributes:
        status (Literal['ACCEPTED'] | Unset):  Default: 'ACCEPTED'.
    """

    status: Literal["ACCEPTED"] | Unset = "ACCEPTED"
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        status = self.status

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if status is not UNSET:
            field_dict["status"] = status

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        status = cast(Literal["ACCEPTED"] | Unset, d.pop("status", UNSET))
        if status != "ACCEPTED" and not isinstance(status, Unset):
            raise ValueError(f"status must match const 'ACCEPTED', got '{status}'")

        remote_source_webhook_response_schema = cls(
            status=status,
        )

        remote_source_webhook_response_schema.additional_properties = d
        return remote_source_webhook_response_schema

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
