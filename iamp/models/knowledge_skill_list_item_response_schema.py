from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="KnowledgeSkillListItemResponseSchema")


@_attrs_define
class KnowledgeSkillListItemResponseSchema:
    """One skill in the organisation's skill listing.

    Attributes:
        node_id (int):
        name (str):
        parent_id (int | None):
        path (str):
        description (str): From the published version, or from the latest version when the skill has never been
            published.
        tags (list[str]):
        published_version_id (int | None): Null while the skill has never been published.
        draft_version_id (int | None): The open draft, if unpublished changes are waiting.
    """

    node_id: int
    name: str
    parent_id: int | None
    path: str
    description: str
    tags: list[str]
    published_version_id: int | None
    draft_version_id: int | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        node_id = self.node_id

        name = self.name

        parent_id: int | None
        parent_id = self.parent_id

        path = self.path

        description = self.description

        tags = self.tags

        published_version_id: int | None
        published_version_id = self.published_version_id

        draft_version_id: int | None
        draft_version_id = self.draft_version_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "node_id": node_id,
                "name": name,
                "parent_id": parent_id,
                "path": path,
                "description": description,
                "tags": tags,
                "published_version_id": published_version_id,
                "draft_version_id": draft_version_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        node_id = d.pop("node_id")

        name = d.pop("name")

        def _parse_parent_id(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        parent_id = _parse_parent_id(d.pop("parent_id"))

        path = d.pop("path")

        description = d.pop("description")

        tags = cast(list[str], d.pop("tags"))

        def _parse_published_version_id(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        published_version_id = _parse_published_version_id(
            d.pop("published_version_id")
        )

        def _parse_draft_version_id(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        draft_version_id = _parse_draft_version_id(d.pop("draft_version_id"))

        knowledge_skill_list_item_response_schema = cls(
            node_id=node_id,
            name=name,
            parent_id=parent_id,
            path=path,
            description=description,
            tags=tags,
            published_version_id=published_version_id,
            draft_version_id=draft_version_id,
        )

        knowledge_skill_list_item_response_schema.additional_properties = d
        return knowledge_skill_list_item_response_schema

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
