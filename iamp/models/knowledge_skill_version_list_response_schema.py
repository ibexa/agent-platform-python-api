from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.knowledge_skill_version_list_item_response_schema import (
        KnowledgeSkillVersionListItemResponseSchema,
    )


T = TypeVar("T", bound="KnowledgeSkillVersionListResponseSchema")


@_attrs_define
class KnowledgeSkillVersionListResponseSchema:
    """A skill's version history, newest first.

    Attributes:
        data (list[KnowledgeSkillVersionListItemResponseSchema]):
        total_count (int):
        published_version_id (int | None): The version agents are served; null until first published.
    """

    data: list[KnowledgeSkillVersionListItemResponseSchema]
    total_count: int
    published_version_id: int | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        data = []
        for data_item_data in self.data:
            data_item = data_item_data.to_dict()
            data.append(data_item)

        total_count = self.total_count

        published_version_id: int | None
        published_version_id = self.published_version_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "data": data,
                "total_count": total_count,
                "published_version_id": published_version_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.knowledge_skill_version_list_item_response_schema import (
            KnowledgeSkillVersionListItemResponseSchema,  # noqa: PLC0415
        )

        d = dict(src_dict)
        data = []
        _data = d.pop("data")
        for data_item_data in _data:
            data_item = KnowledgeSkillVersionListItemResponseSchema.from_dict(
                data_item_data
            )

            data.append(data_item)

        total_count = d.pop("total_count")

        def _parse_published_version_id(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        published_version_id = _parse_published_version_id(
            d.pop("published_version_id")
        )

        knowledge_skill_version_list_response_schema = cls(
            data=data,
            total_count=total_count,
            published_version_id=published_version_id,
        )

        knowledge_skill_version_list_response_schema.additional_properties = d
        return knowledge_skill_version_list_response_schema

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
