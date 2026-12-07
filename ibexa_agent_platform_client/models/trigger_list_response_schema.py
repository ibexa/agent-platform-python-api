from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.trigger_response_schema import TriggerResponseSchema


T = TypeVar("T", bound="TriggerListResponseSchema")


@_attrs_define
class TriggerListResponseSchema:
    """Response schema for the paginated trigger list endpoint.

    Attributes:
        triggers (list[TriggerResponseSchema]):
        total_count (int):
    """

    triggers: list[TriggerResponseSchema]
    total_count: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        triggers = []
        for triggers_item_data in self.triggers:
            triggers_item = triggers_item_data.to_dict()
            triggers.append(triggers_item)

        total_count = self.total_count

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "triggers": triggers,
                "total_count": total_count,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.trigger_response_schema import TriggerResponseSchema  # noqa: PLC0415

        d = dict(src_dict)
        triggers = []
        _triggers = d.pop("triggers")
        for triggers_item_data in _triggers:
            triggers_item = TriggerResponseSchema.from_dict(triggers_item_data)

            triggers.append(triggers_item)

        total_count = d.pop("total_count")

        trigger_list_response_schema = cls(
            triggers=triggers,
            total_count=total_count,
        )

        trigger_list_response_schema.additional_properties = d
        return trigger_list_response_schema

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
