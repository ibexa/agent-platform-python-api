from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.evaluation_outcome import EvaluationOutcome
from ..models.evaluation_target_type import EvaluationTargetType

if TYPE_CHECKING:
    from ..models.evaluation_metric_result_schema import EvaluationMetricResultSchema


T = TypeVar("T", bound="EvaluationTargetDetailResponseSchema")


@_attrs_define
class EvaluationTargetDetailResponseSchema:
    """Evaluation-target detail: the list item plus every per-metric result.

    Attributes:
        id (int):
        target_type (EvaluationTargetType): What kind of thing a metric is being computed for.
        execution_id (int | None):
        message_id (int | None):
        conversation_id (int | None):
        overall_score (float | None): Weighted average across every computed metric, or null until evaluation finishes.
        outcome (EvaluationOutcome): An evaluation target's run-level result, derived from `eval_passed`.

            `NOT_EVALUATED` maps to `eval_passed IS NULL` (evaluation not finished
            yet, e.g. still queued or skipped by sampling before this target was
            created). This is deliberately the run-level aggregate only — per-metric
            pass/fail is tracked separately (`EvaluationResultRecord.passed`), so
            filtering/grouping by this enum still can't distinguish "which metric
            failed"; use the per-metric results for that.
        created_at (datetime.datetime):
        results (list[EvaluationMetricResultSchema]): Every metric computed for this target, in no particular order.
    """

    id: int
    target_type: EvaluationTargetType
    execution_id: int | None
    message_id: int | None
    conversation_id: int | None
    overall_score: float | None
    outcome: EvaluationOutcome
    created_at: datetime.datetime
    results: list[EvaluationMetricResultSchema]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        target_type = self.target_type.value

        execution_id: int | None
        execution_id = self.execution_id

        message_id: int | None
        message_id = self.message_id

        conversation_id: int | None
        conversation_id = self.conversation_id

        overall_score: float | None
        overall_score = self.overall_score

        outcome = self.outcome.value

        created_at = self.created_at.isoformat()

        results = []
        for results_item_data in self.results:
            results_item = results_item_data.to_dict()
            results.append(results_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "target_type": target_type,
                "execution_id": execution_id,
                "message_id": message_id,
                "conversation_id": conversation_id,
                "overall_score": overall_score,
                "outcome": outcome,
                "created_at": created_at,
                "results": results,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.evaluation_metric_result_schema import (
            EvaluationMetricResultSchema,  # noqa: PLC0415
        )

        d = dict(src_dict)
        id = d.pop("id")

        target_type = EvaluationTargetType(d.pop("target_type"))

        def _parse_execution_id(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        execution_id = _parse_execution_id(d.pop("execution_id"))

        def _parse_message_id(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        message_id = _parse_message_id(d.pop("message_id"))

        def _parse_conversation_id(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        conversation_id = _parse_conversation_id(d.pop("conversation_id"))

        def _parse_overall_score(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        overall_score = _parse_overall_score(d.pop("overall_score"))

        outcome = EvaluationOutcome(d.pop("outcome"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        results = []
        _results = d.pop("results")
        for results_item_data in _results:
            results_item = EvaluationMetricResultSchema.from_dict(results_item_data)

            results.append(results_item)

        evaluation_target_detail_response_schema = cls(
            id=id,
            target_type=target_type,
            execution_id=execution_id,
            message_id=message_id,
            conversation_id=conversation_id,
            overall_score=overall_score,
            outcome=outcome,
            created_at=created_at,
            results=results,
        )

        evaluation_target_detail_response_schema.additional_properties = d
        return evaluation_target_detail_response_schema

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
