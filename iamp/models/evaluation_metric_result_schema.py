from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="EvaluationMetricResultSchema")


@_attrs_define
class EvaluationMetricResultSchema:
    """One metric's computed value for an evaluation target.

    Attributes:
        metric_id (str):
        value (float):
        unit (str):
        passed (bool | None): Whether this metric individually passed its configured threshold, or null if not yet
            evaluated.
        computed_at (datetime.datetime):
    """

    metric_id: str
    value: float
    unit: str
    passed: bool | None
    computed_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        metric_id = self.metric_id

        value = self.value

        unit = self.unit

        passed: bool | None
        passed = self.passed

        computed_at = self.computed_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "metric_id": metric_id,
                "value": value,
                "unit": unit,
                "passed": passed,
                "computed_at": computed_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        metric_id = d.pop("metric_id")

        value = d.pop("value")

        unit = d.pop("unit")

        def _parse_passed(data: object) -> bool | None:
            if data is None:
                return data
            return cast(bool | None, data)

        passed = _parse_passed(d.pop("passed"))

        computed_at = datetime.datetime.fromisoformat(d.pop("computed_at"))

        evaluation_metric_result_schema = cls(
            metric_id=metric_id,
            value=value,
            unit=unit,
            passed=passed,
            computed_at=computed_at,
        )

        evaluation_metric_result_schema.additional_properties = d
        return evaluation_metric_result_schema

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
