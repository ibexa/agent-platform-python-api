from __future__ import annotations

from collections.abc import Mapping
from typing import (
    Any,
    Literal,
    TypeVar,
    cast,
)

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="BarChartBlock")


@_attrs_define
class BarChartBlock:
    """
    Attributes:
        type_ (Literal['bar_chart']):
        title (str):
        labels (list[str]):
        data (list[float]):
        id (str | Unset):
    """

    type_: Literal["bar_chart"]
    title: str
    labels: list[str]
    data: list[float]
    id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_

        title = self.title

        labels = self.labels

        data = self.data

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
        d = dict(src_dict)
        type_ = cast(Literal["bar_chart"], d.pop("type"))
        if type_ != "bar_chart":
            raise ValueError(f"type must match const 'bar_chart', got '{type_}'")

        title = d.pop("title")

        labels = cast(list[str], d.pop("labels"))

        data = cast(list[float], d.pop("data"))

        id = d.pop("id", UNSET)

        bar_chart_block = cls(
            type_=type_,
            title=title,
            labels=labels,
            data=data,
            id=id,
        )

        bar_chart_block.additional_properties = d
        return bar_chart_block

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
