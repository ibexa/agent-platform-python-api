from __future__ import annotations

from collections.abc import Mapping
from typing import (
    TYPE_CHECKING,
    Any,
    Literal,
    TypeVar,
    cast,
)

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.line_chart_data_point import LineChartDataPoint


T = TypeVar("T", bound="LineChartBlock")


@_attrs_define
class LineChartBlock:
    """Line chart with one or more series.

    `labels` holds the SERIES NAMES shown in the legend (e.g. ["Revenue", "Costs"]),
    NOT the x-axis tick labels. X-axis values come from the `x` field of each data
    point. For a single-line chart, `labels` has exactly one entry and `data` has
    exactly one inner list.

        Attributes:
            type_ (Literal['line_chart']):
            title (str): Chart title, e.g. 'Monthly Active Users'
            labels (list[str]): Series names displayed in the legend — one entry per line on the chart. Example: ['Revenue']
                for a single-line chart, ['Revenue', 'Costs'] for two lines. Do NOT put x-axis tick labels (dates, periods)
                here; those belong in data[i].x.
            data (list[list[LineChartDataPoint]]): One inner list per series; must have the same length as `labels`. Each
                element is an (x, y) point where x is the x-axis tick label (e.g. 'Jan 2024', 'Q1') and y is the numeric value.
            id (str | Unset):
    """

    type_: Literal["line_chart"]
    title: str
    labels: list[str]
    data: list[list[LineChartDataPoint]]
    id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_

        title = self.title

        labels = self.labels

        data = []
        for data_item_data in self.data:
            data_item = []
            for data_item_item_data in data_item_data:
                data_item_item = data_item_item_data.to_dict()
                data_item.append(data_item_item)

            data.append(data_item)

        id = self.id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "type": type_,
                "title": title,
                "labels": labels,
                "data": data,
            }
        )
        if id is not UNSET:
            field_dict["id"] = id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.line_chart_data_point import LineChartDataPoint  # noqa: PLC0415

        d = dict(src_dict)
        type_ = cast(Literal["line_chart"], d.pop("type"))
        if type_ != "line_chart":
            raise ValueError(f"type must match const 'line_chart', got '{type_}'")

        title = d.pop("title")

        labels = cast(list[str], d.pop("labels"))

        data = []
        _data = d.pop("data")
        for data_item_data in _data:
            data_item = []
            _data_item = data_item_data
            for data_item_item_data in _data_item:
                data_item_item = LineChartDataPoint.from_dict(data_item_item_data)

                data_item.append(data_item_item)

            data.append(data_item)

        id = d.pop("id", UNSET)

        line_chart_block = cls(
            type_=type_,
            title=title,
            labels=labels,
            data=data,
            id=id,
        )

        line_chart_block.additional_properties = d
        return line_chart_block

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
