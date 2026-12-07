from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.trigger_category_response_schema import TriggerCategoryResponseSchema


T = TypeVar("T", bound="TriggerCategoryListResponseSchema")


@_attrs_define
class TriggerCategoryListResponseSchema:
    """Pydantic schema for the trigger category list response.

    Attributes:
        categories (list[TriggerCategoryResponseSchema]):
        total_count (int):
    """

    categories: list[TriggerCategoryResponseSchema]
    total_count: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        categories = []
        for categories_item_data in self.categories:
            categories_item = categories_item_data.to_dict()
            categories.append(categories_item)

        total_count = self.total_count

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "categories": categories,
                "total_count": total_count,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.trigger_category_response_schema import (
            TriggerCategoryResponseSchema,  # noqa: PLC0415
        )

        d = dict(src_dict)
        categories = []
        _categories = d.pop("categories")
        for categories_item_data in _categories:
            categories_item = TriggerCategoryResponseSchema.from_dict(
                categories_item_data
            )

            categories.append(categories_item)

        total_count = d.pop("total_count")

        trigger_category_list_response_schema = cls(
            categories=categories,
            total_count=total_count,
        )

        trigger_category_list_response_schema.additional_properties = d
        return trigger_category_list_response_schema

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
