from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="ConversationBookmarkPayloadSchema")


@_attrs_define
class ConversationBookmarkPayloadSchema:
    """Pydantic schema for bookmarking or unbookmarking a conversation.

    Attributes:
        is_bookmarked (bool): True to bookmark the conversation, false to remove the bookmark
    """

    is_bookmarked: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        is_bookmarked = self.is_bookmarked

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "is_bookmarked": is_bookmarked,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        is_bookmarked = d.pop("is_bookmarked")

        conversation_bookmark_payload_schema = cls(
            is_bookmarked=is_bookmarked,
        )

        conversation_bookmark_payload_schema.additional_properties = d
        return conversation_bookmark_payload_schema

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
