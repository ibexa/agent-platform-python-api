from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.evaluation_outcome import EvaluationOutcome
from ..models.evaluation_target_type import EvaluationTargetType

T = TypeVar("T", bound="EvaluationTargetListItemResponseSchema")


@_attrs_define
class EvaluationTargetListItemResponseSchema:
    """One row of the evaluation-target drill-down list — a lean projection,
    with no per-metric results (see `EvaluationTargetDetailResponseSchema`).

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
    """

    id: int
    target_type: EvaluationTargetType
    execution_id: int | None
    message_id: int | None
    conversation_id: int | None
    overall_score: float | None
    outcome: EvaluationOutcome
    created_at: datetime.datetime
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
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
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

        evaluation_target_list_item_response_schema = cls(
            id=id,
            target_type=target_type,
            execution_id=execution_id,
            message_id=message_id,
            conversation_id=conversation_id,
            overall_score=overall_score,
            outcome=outcome,
            created_at=created_at,
        )

        evaluation_target_list_item_response_schema.additional_properties = d
        return evaluation_target_list_item_response_schema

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
