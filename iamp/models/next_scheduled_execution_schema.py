from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.trigger_info_schema import TriggerInfoSchema


T = TypeVar("T", bound="NextScheduledExecutionSchema")


@_attrs_define
class NextScheduledExecutionSchema:
    """The earliest upcoming scheduled execution for an agent.

    Attributes:
        next_execution_at (datetime.datetime):
        trigger (TriggerInfoSchema): Resolved trigger info attached to an execution or aggregate row.
    """

    next_execution_at: datetime.datetime
    trigger: TriggerInfoSchema
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        next_execution_at = self.next_execution_at.isoformat()

        trigger = self.trigger.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "next_execution_at": next_execution_at,
                "trigger": trigger,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.trigger_info_schema import TriggerInfoSchema  # noqa: PLC0415

        d = dict(src_dict)
        next_execution_at = datetime.datetime.fromisoformat(d.pop("next_execution_at"))

        trigger = TriggerInfoSchema.from_dict(d.pop("trigger"))

        next_scheduled_execution_schema = cls(
            next_execution_at=next_execution_at,
            trigger=trigger,
        )

        next_scheduled_execution_schema.additional_properties = d
        return next_scheduled_execution_schema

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
