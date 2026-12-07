from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.trigger_type import TriggerType

T = TypeVar("T", bound="TriggerTypeExecutionCountSchema")


@_attrs_define
class TriggerTypeExecutionCountSchema:
    """Execution count for one coarse `TriggerType` bucket.

    Attributes:
        trigger_type (TriggerType): Coarse bucket a snapshotted `trigger_definition_id` maps to.

            Scheduler alone has six definition ids (one per cadence), all of which
            bucket to SCHEDULER — this is "how was it started", not "which specific
            trigger fired" (see `top_triggers_by_execution_count` for the latter).
        execution_count (int):
    """

    trigger_type: TriggerType
    execution_count: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        trigger_type = self.trigger_type.value

        execution_count = self.execution_count

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "trigger_type": trigger_type,
                "execution_count": execution_count,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        trigger_type = TriggerType(d.pop("trigger_type"))

        execution_count = d.pop("execution_count")

        trigger_type_execution_count_schema = cls(
            trigger_type=trigger_type,
            execution_count=execution_count,
        )

        trigger_type_execution_count_schema.additional_properties = d
        return trigger_type_execution_count_schema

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
