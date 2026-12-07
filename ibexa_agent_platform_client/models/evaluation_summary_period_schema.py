from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="EvaluationSummaryPeriodSchema")


@_attrs_define
class EvaluationSummaryPeriodSchema:
    """Evaluation pass/fail counts and average overall_score for a single time period.

    Attributes:
        period (str): Period label (e.g. '2024-01-15', '2024-01', '2024')
        passed_count (int): Targets with eval_passed = true.
        failed_count (int): Targets with eval_passed = false.
        not_evaluated_count (int): Targets with no eval_passed recorded yet (evaluation not finished).
        average_score (float | None): Average overall_score across targets with a recorded score, or null if none.
    """

    period: str
    passed_count: int
    failed_count: int
    not_evaluated_count: int
    average_score: float | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        period = self.period

        passed_count = self.passed_count

        failed_count = self.failed_count

        not_evaluated_count = self.not_evaluated_count

        average_score: float | None
        average_score = self.average_score

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "period": period,
                "passed_count": passed_count,
                "failed_count": failed_count,
                "not_evaluated_count": not_evaluated_count,
                "average_score": average_score,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        period = d.pop("period")

        passed_count = d.pop("passed_count")

        failed_count = d.pop("failed_count")

        not_evaluated_count = d.pop("not_evaluated_count")

        def _parse_average_score(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        average_score = _parse_average_score(d.pop("average_score"))

        evaluation_summary_period_schema = cls(
            period=period,
            passed_count=passed_count,
            failed_count=failed_count,
            not_evaluated_count=not_evaluated_count,
            average_score=average_score,
        )

        evaluation_summary_period_schema.additional_properties = d
        return evaluation_summary_period_schema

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
