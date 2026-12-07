from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.evaluation_target_type import EvaluationTargetType

T = TypeVar("T", bound="EvaluationMetricPeriodSchema")


@_attrs_define
class EvaluationMetricPeriodSchema:
    """A single metric's average value and pass/fail/not-evaluated counts,
    for one (time period, target_type).

        Attributes:
            period (str): Period label (e.g. '2024-01-15', '2024-01', '2024')
            target_type (EvaluationTargetType): What kind of thing a metric is being computed for.
            metric_id (str):
            average_value (float): Average across computed values. 0.0 (not a real average) if this metric was eligible but
                never actually computed in this period — check count == 0 to distinguish that case.
            unit (str):
            count (int): Number of computed values contributing to the average.
            passed_count (int): Targets of this target_type where this metric passed.
            failed_count (int): Targets of this target_type where this metric failed.
            not_evaluated_count (int): Targets of this target_type eligible for this metric with no passed/failed result
                yet.
    """

    period: str
    target_type: EvaluationTargetType
    metric_id: str
    average_value: float
    unit: str
    count: int
    passed_count: int
    failed_count: int
    not_evaluated_count: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        period = self.period

        target_type = self.target_type.value

        metric_id = self.metric_id

        average_value = self.average_value

        unit = self.unit

        count = self.count

        passed_count = self.passed_count

        failed_count = self.failed_count

        not_evaluated_count = self.not_evaluated_count

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "period": period,
                "target_type": target_type,
                "metric_id": metric_id,
                "average_value": average_value,
                "unit": unit,
                "count": count,
                "passed_count": passed_count,
                "failed_count": failed_count,
                "not_evaluated_count": not_evaluated_count,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        period = d.pop("period")

        target_type = EvaluationTargetType(d.pop("target_type"))

        metric_id = d.pop("metric_id")

        average_value = d.pop("average_value")

        unit = d.pop("unit")

        count = d.pop("count")

        passed_count = d.pop("passed_count")

        failed_count = d.pop("failed_count")

        not_evaluated_count = d.pop("not_evaluated_count")

        evaluation_metric_period_schema = cls(
            period=period,
            target_type=target_type,
            metric_id=metric_id,
            average_value=average_value,
            unit=unit,
            count=count,
            passed_count=passed_count,
            failed_count=failed_count,
            not_evaluated_count=not_evaluated_count,
        )

        evaluation_metric_period_schema.additional_properties = d
        return evaluation_metric_period_schema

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
