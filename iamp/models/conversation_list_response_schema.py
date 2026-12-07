from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.conversation_list_item_response_schema import (
        ConversationListItemResponseSchema,
    )


T = TypeVar("T", bound="ConversationListResponseSchema")


@_attrs_define
class ConversationListResponseSchema:
    """Pydantic schema for conversation list response.

    Attributes:
        conversations (list[ConversationListItemResponseSchema]):
        total_count (int):
    """

    conversations: list[ConversationListItemResponseSchema]
    total_count: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        conversations = []
        for conversations_item_data in self.conversations:
            conversations_item = conversations_item_data.to_dict()
            conversations.append(conversations_item)

        total_count = self.total_count

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "conversations": conversations,
                "total_count": total_count,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.conversation_list_item_response_schema import (
            ConversationListItemResponseSchema,  # noqa: PLC0415
        )

        d = dict(src_dict)
        conversations = []
        _conversations = d.pop("conversations")
        for conversations_item_data in _conversations:
            conversations_item = ConversationListItemResponseSchema.from_dict(
                conversations_item_data
            )

            conversations.append(conversations_item)

        total_count = d.pop("total_count")

        conversation_list_response_schema = cls(
            conversations=conversations,
            total_count=total_count,
        )

        conversation_list_response_schema.additional_properties = d
        return conversation_list_response_schema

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
