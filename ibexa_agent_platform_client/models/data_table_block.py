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

T = TypeVar("T", bound="DataTableBlock")


@_attrs_define
class DataTableBlock:
    """
    Attributes:
        type_ (Literal['data_table']):
        columns (list[str]):
        data (list[list[Any]]):
        id (str | Unset):
    """

    type_: Literal["data_table"]
    columns: list[str]
    data: list[list[Any]]
    id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_

        columns = self.columns

        data = []
        for data_item_data in self.data:
            data_item = data_item_data

            data.append(data_item)

        id = self.id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "type": type_,
                "columns": columns,
                "data": data,
            }
        )
        if id is not UNSET:
            field_dict["id"] = id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        type_ = cast(Literal["data_table"], d.pop("type"))
        if type_ != "data_table":
            raise ValueError(f"type must match const 'data_table', got '{type_}'")

        columns = cast(list[str], d.pop("columns"))

        data = []
        _data = d.pop("data")
        for data_item_data in _data:
            data_item = cast(list[Any], data_item_data)

            data.append(data_item)

        id = d.pop("id", UNSET)

        data_table_block = cls(
            type_=type_,
            columns=columns,
            data=data,
            id=id,
        )

        data_table_block.additional_properties = d
        return data_table_block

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
