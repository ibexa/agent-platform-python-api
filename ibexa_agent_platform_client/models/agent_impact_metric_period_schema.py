from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="AgentImpactMetricPeriodSchema")


@_attrs_define
class AgentImpactMetricPeriodSchema:
    """Aggregated impact-metric value for one metric type/unit in a single time period, for one agent.

    Attributes:
        period (str): Period label (e.g. '2024-01-15', '2024-01', '2024')
        metric_type (str):
        unit (str):
        value (int):
        execution_count (int): Number of successful runs contributing to value.
    """

    period: str
    metric_type: str
    unit: str
    value: int
    execution_count: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        period = self.period

        metric_type = self.metric_type

        unit = self.unit

        value = self.value

        execution_count = self.execution_count

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "period": period,
                "metric_type": metric_type,
                "unit": unit,
                "value": value,
                "execution_count": execution_count,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        period = d.pop("period")

        metric_type = d.pop("metric_type")

        unit = d.pop("unit")

        value = d.pop("value")

        execution_count = d.pop("execution_count")

        agent_impact_metric_period_schema = cls(
            period=period,
            metric_type=metric_type,
            unit=unit,
            value=value,
            execution_count=execution_count,
        )

        agent_impact_metric_period_schema.additional_properties = d
        return agent_impact_metric_period_schema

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
