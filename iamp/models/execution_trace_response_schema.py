from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.execution_trace_step_response_schema import (
        ExecutionTraceStepResponseSchema,
    )


T = TypeVar("T", bound="ExecutionTraceResponseSchema")


@_attrs_define
class ExecutionTraceResponseSchema:
    """A page of a run's trace, in the order the steps started.

    Attributes:
        data (list[ExecutionTraceStepResponseSchema]): The steps
        next_cursor (int | None): Pass as `cursor` to read the next page. Null on the last page
        has_more (bool): Whether another page follows
        recorded (bool): False when the run has no recorded attempt: it is from before the trace, or it never started
            (still queued, canceled before it started, or refused before starting). Its steps, if any, are rebuilt from its
            conversation, and what only the trace records (the attempt, the model, tokens, the end time, credits) is null. A
            recorded run can still have no steps, if it failed before its first model call
    """

    data: list[ExecutionTraceStepResponseSchema]
    next_cursor: int | None
    has_more: bool
    recorded: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        data = []
        for data_item_data in self.data:
            data_item = data_item_data.to_dict()
            data.append(data_item)

        next_cursor: int | None
        next_cursor = self.next_cursor

        has_more = self.has_more

        recorded = self.recorded

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "data": data,
                "next_cursor": next_cursor,
                "has_more": has_more,
                "recorded": recorded,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.execution_trace_step_response_schema import (
            ExecutionTraceStepResponseSchema,  # noqa: PLC0415
        )

        d = dict(src_dict)
        data = []
        _data = d.pop("data")
        for data_item_data in _data:
            data_item = ExecutionTraceStepResponseSchema.from_dict(data_item_data)

            data.append(data_item)

        def _parse_next_cursor(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        next_cursor = _parse_next_cursor(d.pop("next_cursor"))

        has_more = d.pop("has_more")

        recorded = d.pop("recorded")

        execution_trace_response_schema = cls(
            data=data,
            next_cursor=next_cursor,
            has_more=has_more,
            recorded=recorded,
        )

        execution_trace_response_schema.additional_properties = d
        return execution_trace_response_schema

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
