from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.execution_duration_stats_schema import ExecutionDurationStatsSchema


T = TypeVar("T", bound="ExecutionsWindowStatsSchema")


@_attrs_define
class ExecutionsWindowStatsSchema:
    """Execution totals, success rate and duration stats over one closed date window.

    Attributes:
        date_from (str): Start of the window, YYYY-MM-DD, inclusive
        date_to (str): End of the window, YYYY-MM-DD, inclusive
        total_count (int): Total executions started in this window
        success_count (int): Executions that succeeded in this window
        success_rate (None | str): success_count / total_count, or null when total_count is 0
        duration_stats (ExecutionDurationStatsSchema): Execution duration statistics.

            Only executions with a recorded duration contribute — see
            `count`'s description.
    """

    date_from: str
    date_to: str
    total_count: int
    success_count: int
    success_rate: None | str
    duration_stats: ExecutionDurationStatsSchema
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        date_from = self.date_from

        date_to = self.date_to

        total_count = self.total_count

        success_count = self.success_count

        success_rate: None | str
        success_rate = self.success_rate

        duration_stats = self.duration_stats.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "date_from": date_from,
                "date_to": date_to,
                "total_count": total_count,
                "success_count": success_count,
                "success_rate": success_rate,
                "duration_stats": duration_stats,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.execution_duration_stats_schema import (
            ExecutionDurationStatsSchema,  # noqa: PLC0415
        )

        d = dict(src_dict)
        date_from = d.pop("date_from")

        date_to = d.pop("date_to")

        total_count = d.pop("total_count")

        success_count = d.pop("success_count")

        def _parse_success_rate(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        success_rate = _parse_success_rate(d.pop("success_rate"))

        duration_stats = ExecutionDurationStatsSchema.from_dict(d.pop("duration_stats"))

        executions_window_stats_schema = cls(
            date_from=date_from,
            date_to=date_to,
            total_count=total_count,
            success_count=success_count,
            success_rate=success_rate,
            duration_stats=duration_stats,
        )

        executions_window_stats_schema.additional_properties = d
        return executions_window_stats_schema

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
