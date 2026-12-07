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

from ..models.image_block_size import ImageBlockSize
from ..types import UNSET, Unset

T = TypeVar("T", bound="ImageBlock")


@_attrs_define
class ImageBlock:
    """
    Attributes:
        type_ (Literal['image']):
        url (str):
        id (str | Unset):
        size (ImageBlockSize | Unset): Display size of the image: sm, md, lg, or full (full container width). Default:
            ImageBlockSize.MD.
    """

    type_: Literal["image"]
    url: str
    id: str | Unset = UNSET
    size: ImageBlockSize | Unset = ImageBlockSize.MD
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_

        url = self.url

        id = self.id

        size: str | Unset = UNSET
        if not isinstance(self.size, Unset):
            size = self.size.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "type": type_,
                "url": url,
            }
        )
        if id is not UNSET:
            field_dict["id"] = id
        if size is not UNSET:
            field_dict["size"] = size

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        type_ = cast(Literal["image"], d.pop("type"))
        if type_ != "image":
            raise ValueError(f"type must match const 'image', got '{type_}'")

        url = d.pop("url")

        id = d.pop("id", UNSET)

        _size = d.pop("size", UNSET)
        size: ImageBlockSize | Unset
        if isinstance(_size, Unset):
            size = UNSET
        else:
            size = ImageBlockSize(_size)

        image_block = cls(
            type_=type_,
            url=url,
            id=id,
            size=size,
        )

        image_block.additional_properties = d
        return image_block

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
