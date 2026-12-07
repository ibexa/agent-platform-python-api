from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="WebhookResponseSchema")


@_attrs_define
class WebhookResponseSchema:
    """Response schema for webhook endpoint.

    Attributes:
        execution_id (int | None):
        status (str):
    """

    execution_id: int | None
    status: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        execution_id: int | None
        execution_id = self.execution_id

        status = self.status

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "execution_id": execution_id,
                "status": status,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_execution_id(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        execution_id = _parse_execution_id(d.pop("execution_id"))

        status = d.pop("status")

        webhook_response_schema = cls(
            execution_id=execution_id,
            status=status,
        )

        webhook_response_schema.additional_properties = d
        return webhook_response_schema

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
