from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.execution_list_item_response_schema import (
        ExecutionListItemResponseSchema,
    )


T = TypeVar("T", bound="ExecutionListResponseSchema")


@_attrs_define
class ExecutionListResponseSchema:
    """Pydantic schema for agent execution list response.

    Attributes:
        executions (list[ExecutionListItemResponseSchema]):
        total_count (int):
    """

    executions: list[ExecutionListItemResponseSchema]
    total_count: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        executions = []
        for executions_item_data in self.executions:
            executions_item = executions_item_data.to_dict()
            executions.append(executions_item)

        total_count = self.total_count

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "executions": executions,
                "total_count": total_count,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.execution_list_item_response_schema import (
            ExecutionListItemResponseSchema,  # noqa: PLC0415
        )

        d = dict(src_dict)
        executions = []
        _executions = d.pop("executions")
        for executions_item_data in _executions:
            executions_item = ExecutionListItemResponseSchema.from_dict(
                executions_item_data
            )

            executions.append(executions_item)

        total_count = d.pop("total_count")

        execution_list_response_schema = cls(
            executions=executions,
            total_count=total_count,
        )

        execution_list_response_schema.additional_properties = d
        return execution_list_response_schema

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
