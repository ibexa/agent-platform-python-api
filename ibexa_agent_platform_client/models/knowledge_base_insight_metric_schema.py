from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.knowledge_base_insight_period_schema import (
        KnowledgeBaseInsightPeriodSchema,
    )


T = TypeVar("T", bound="KnowledgeBaseInsightMetricSchema")


@_attrs_define
class KnowledgeBaseInsightMetricSchema:
    """A single overview metric: its current total, last month's baseline, and change.

    Attributes:
        value (int): Current live count.
        previous_value (int): Count before the current calendar month started, the baseline `change`/`change_ratio`
            compare against.
        change (int): `value` minus `previous_value`.
        change_ratio (float | None): `change` as a fraction of `previous_value` (0.126 is a 12.6% rise). Null when
            `previous_value` is zero: growth from zero has no ratio — show `change` instead.
        series (list[KnowledgeBaseInsightPeriodSchema] | None | Unset): New occurrences per period across the requested
            date range, zero-filled. Null for metrics that are inherently a snapshot rather than a flow (currently only
            `stale_drafts`).
    """

    value: int
    previous_value: int
    change: int
    change_ratio: float | None
    series: list[KnowledgeBaseInsightPeriodSchema] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        value = self.value

        previous_value = self.previous_value

        change = self.change

        change_ratio: float | None
        change_ratio = self.change_ratio

        series: list[dict[str, Any]] | None | Unset
        if isinstance(self.series, Unset):
            series = UNSET
        elif isinstance(self.series, list):
            series = []
            for series_type_0_item_data in self.series:
                series_type_0_item = series_type_0_item_data.to_dict()
                series.append(series_type_0_item)

        else:
            series = self.series

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "value": value,
                "previous_value": previous_value,
                "change": change,
                "change_ratio": change_ratio,
            }
        )
        if series is not UNSET:
            field_dict["series"] = series

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.knowledge_base_insight_period_schema import (
            KnowledgeBaseInsightPeriodSchema,  # noqa: PLC0415
        )

        d = dict(src_dict)
        value = d.pop("value")

        previous_value = d.pop("previous_value")

        change = d.pop("change")

        def _parse_change_ratio(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        change_ratio = _parse_change_ratio(d.pop("change_ratio"))

        def _parse_series(
            data: object,
        ) -> list[KnowledgeBaseInsightPeriodSchema] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                series_type_0 = []
                _series_type_0 = data
                for series_type_0_item_data in _series_type_0:
                    series_type_0_item = KnowledgeBaseInsightPeriodSchema.from_dict(
                        series_type_0_item_data
                    )

                    series_type_0.append(series_type_0_item)

                return series_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[KnowledgeBaseInsightPeriodSchema] | None | Unset, data)

        series = _parse_series(d.pop("series", UNSET))

        knowledge_base_insight_metric_schema = cls(
            value=value,
            previous_value=previous_value,
            change=change,
            change_ratio=change_ratio,
            series=series,
        )

        knowledge_base_insight_metric_schema.additional_properties = d
        return knowledge_base_insight_metric_schema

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
