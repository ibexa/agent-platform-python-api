from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="EvaluationSamplingRateResponseSchema")


@_attrs_define
class EvaluationSamplingRateResponseSchema:
    """Configured vs. actually-observed evaluation sampling rate for an agent.

    Attributes:
        configured_sample_size (float | None): The agent's configured eval_config.sample_size (0-100), or null if it has
            no evaluation config.
        actual_rate (float | None): evaluated_count / eligible_count * 100 for the period, or null if eligible_count is
            0.
        evaluated_count (int): EXECUTION-type evaluation targets created in the period (i.e. not skipped by sampling).
        eligible_count (int): Every execution for the agent in the period, regardless of status.
    """

    configured_sample_size: float | None
    actual_rate: float | None
    evaluated_count: int
    eligible_count: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        configured_sample_size: float | None
        configured_sample_size = self.configured_sample_size

        actual_rate: float | None
        actual_rate = self.actual_rate

        evaluated_count = self.evaluated_count

        eligible_count = self.eligible_count

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "configured_sample_size": configured_sample_size,
                "actual_rate": actual_rate,
                "evaluated_count": evaluated_count,
                "eligible_count": eligible_count,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_configured_sample_size(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        configured_sample_size = _parse_configured_sample_size(
            d.pop("configured_sample_size")
        )

        def _parse_actual_rate(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        actual_rate = _parse_actual_rate(d.pop("actual_rate"))

        evaluated_count = d.pop("evaluated_count")

        eligible_count = d.pop("eligible_count")

        evaluation_sampling_rate_response_schema = cls(
            configured_sample_size=configured_sample_size,
            actual_rate=actual_rate,
            evaluated_count=evaluated_count,
            eligible_count=eligible_count,
        )

        evaluation_sampling_rate_response_schema.additional_properties = d
        return evaluation_sampling_rate_response_schema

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
