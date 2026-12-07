from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.trigger_info_schema import TriggerInfoSchema


T = TypeVar("T", bound="TopTriggerSchema")


@_attrs_define
class TopTriggerSchema:
    """One of an agent's top triggers by all-time execution count.

    Attributes:
        trigger (TriggerInfoSchema): Resolved trigger info attached to an execution or aggregate row.
        execution_count (int):
    """

    trigger: TriggerInfoSchema
    execution_count: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        trigger = self.trigger.to_dict()

        execution_count = self.execution_count

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "trigger": trigger,
                "execution_count": execution_count,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.trigger_info_schema import TriggerInfoSchema  # noqa: PLC0415

        d = dict(src_dict)
        trigger = TriggerInfoSchema.from_dict(d.pop("trigger"))

        execution_count = d.pop("execution_count")

        top_trigger_schema = cls(
            trigger=trigger,
            execution_count=execution_count,
        )

        top_trigger_schema.additional_properties = d
        return top_trigger_schema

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
