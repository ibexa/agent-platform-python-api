from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.evaluation_metric_period_schema import EvaluationMetricPeriodSchema


T = TypeVar("T", bound="EvaluationMetricBreakdownResponseSchema")


@_attrs_define
class EvaluationMetricBreakdownResponseSchema:
    """Per-metric average-value breakdown response grouped by time period.

    Attributes:
        items (list[EvaluationMetricPeriodSchema]):
    """

    items: list[EvaluationMetricPeriodSchema]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        items = []
        for items_item_data in self.items:
            items_item = items_item_data.to_dict()
            items.append(items_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "items": items,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.evaluation_metric_period_schema import (
            EvaluationMetricPeriodSchema,  # noqa: PLC0415
        )

        d = dict(src_dict)
        items = []
        _items = d.pop("items")
        for items_item_data in _items:
            items_item = EvaluationMetricPeriodSchema.from_dict(items_item_data)

            items.append(items_item)

        evaluation_metric_breakdown_response_schema = cls(
            items=items,
        )

        evaluation_metric_breakdown_response_schema.additional_properties = d
        return evaluation_metric_breakdown_response_schema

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
