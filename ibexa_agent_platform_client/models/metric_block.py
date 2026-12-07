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

T = TypeVar("T", bound="MetricBlock")


@_attrs_define
class MetricBlock:
    """
    Attributes:
        type_ (Literal['metric']):
        name (str):
        value (float):
        id (str | Unset):
        unit (str | Unset):  Default: ''.
        description (str | Unset):  Default: ''.
    """

    type_: Literal["metric"]
    name: str
    value: float
    id: str | Unset = UNSET
    unit: str | Unset = ""
    description: str | Unset = ""
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_

        name = self.name

        value = self.value

        id = self.id

        unit = self.unit

        description = self.description

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "type": type_,
                "name": name,
                "value": value,
            }
        )
        if id is not UNSET:
            field_dict["id"] = id
        if unit is not UNSET:
            field_dict["unit"] = unit
        if description is not UNSET:
            field_dict["description"] = description

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        type_ = cast(Literal["metric"], d.pop("type"))
        if type_ != "metric":
            raise ValueError(f"type must match const 'metric', got '{type_}'")

        name = d.pop("name")

        value = d.pop("value")

        id = d.pop("id", UNSET)

        unit = d.pop("unit", UNSET)

        description = d.pop("description", UNSET)

        metric_block = cls(
            type_=type_,
            name=name,
            value=value,
            id=id,
            unit=unit,
            description=description,
        )

        metric_block.additional_properties = d
        return metric_block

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
