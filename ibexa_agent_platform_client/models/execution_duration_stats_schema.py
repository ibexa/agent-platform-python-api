from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ExecutionDurationStatsSchema")


@_attrs_define
class ExecutionDurationStatsSchema:
    """Execution duration statistics.

    Only executions with a recorded duration contribute — see
    `count`'s description.

        Attributes:
            count (int): Number of executions with a recorded duration that this average/min/max is computed over — not the
                total number of executions in the requested scope. PENDING/STARTED runs have no duration yet and are excluded
                from both.
            min_duration_seconds (int | None):
            max_duration_seconds (int | None):
            average_duration_seconds (None | str | Unset):
    """

    count: int
    min_duration_seconds: int | None
    max_duration_seconds: int | None
    average_duration_seconds: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        count = self.count

        min_duration_seconds: int | None
        min_duration_seconds = self.min_duration_seconds

        max_duration_seconds: int | None
        max_duration_seconds = self.max_duration_seconds

        average_duration_seconds: None | str | Unset
        if isinstance(self.average_duration_seconds, Unset):
            average_duration_seconds = UNSET
        else:
            average_duration_seconds = self.average_duration_seconds

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "count": count,
                "min_duration_seconds": min_duration_seconds,
                "max_duration_seconds": max_duration_seconds,
            }
        )
        if average_duration_seconds is not UNSET:
            field_dict["average_duration_seconds"] = average_duration_seconds

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        count = d.pop("count")

        def _parse_min_duration_seconds(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        min_duration_seconds = _parse_min_duration_seconds(
            d.pop("min_duration_seconds")
        )

        def _parse_max_duration_seconds(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        max_duration_seconds = _parse_max_duration_seconds(
            d.pop("max_duration_seconds")
        )

        def _parse_average_duration_seconds(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        average_duration_seconds = _parse_average_duration_seconds(
            d.pop("average_duration_seconds", UNSET)
        )

        execution_duration_stats_schema = cls(
            count=count,
            min_duration_seconds=min_duration_seconds,
            max_duration_seconds=max_duration_seconds,
            average_duration_seconds=average_duration_seconds,
        )

        execution_duration_stats_schema.additional_properties = d
        return execution_duration_stats_schema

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
