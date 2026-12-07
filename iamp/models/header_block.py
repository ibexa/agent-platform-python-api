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

T = TypeVar("T", bound="HeaderBlock")


@_attrs_define
class HeaderBlock:
    """
    Attributes:
        type_ (Literal['header']):
        text (str):
        id (str | Unset):
        level (int | Unset):  Default: 1.
    """

    type_: Literal["header"]
    text: str
    id: str | Unset = UNSET
    level: int | Unset = 1
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_

        text = self.text

        id = self.id

        level = self.level

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "type": type_,
                "text": text,
            }
        )
        if id is not UNSET:
            field_dict["id"] = id
        if level is not UNSET:
            field_dict["level"] = level

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        type_ = cast(Literal["header"], d.pop("type"))
        if type_ != "header":
            raise ValueError(f"type must match const 'header', got '{type_}'")

        text = d.pop("text")

        id = d.pop("id", UNSET)

        level = d.pop("level", UNSET)

        header_block = cls(
            type_=type_,
            text=text,
            id=id,
            level=level,
        )

        header_block.additional_properties = d
        return header_block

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
