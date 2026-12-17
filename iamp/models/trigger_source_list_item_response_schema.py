from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.trigger_category_response_schema import TriggerCategoryResponseSchema


T = TypeVar("T", bound="TriggerSourceListItemResponseSchema")


@_attrs_define
class TriggerSourceListItemResponseSchema:
    """A trigger source with the categories of the definitions it offers.

    Attributes:
        id (UUID):
        label (str):
        icon_url (None | str):
        categories (list[TriggerCategoryResponseSchema]): Categories of the source's definitions, sorted by label
    """

    id: UUID
    label: str
    icon_url: None | str
    categories: list[TriggerCategoryResponseSchema]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        label = self.label

        icon_url: None | str
        icon_url = self.icon_url

        categories = []
        for categories_item_data in self.categories:
            categories_item = categories_item_data.to_dict()
            categories.append(categories_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "label": label,
                "icon_url": icon_url,
                "categories": categories,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.trigger_category_response_schema import (
            TriggerCategoryResponseSchema,  # noqa: PLC0415
        )

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        label = d.pop("label")

        def _parse_icon_url(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        icon_url = _parse_icon_url(d.pop("icon_url"))

        categories = []
        _categories = d.pop("categories")
        for categories_item_data in _categories:
            categories_item = TriggerCategoryResponseSchema.from_dict(
                categories_item_data
            )

            categories.append(categories_item)

        trigger_source_list_item_response_schema = cls(
            id=id,
            label=label,
            icon_url=icon_url,
            categories=categories,
        )

        trigger_source_list_item_response_schema.additional_properties = d
        return trigger_source_list_item_response_schema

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
