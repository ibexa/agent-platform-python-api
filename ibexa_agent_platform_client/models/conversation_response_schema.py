from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.conversation_response_schema_context_type_0 import (
        ConversationResponseSchemaContextType0,
    )


T = TypeVar("T", bound="ConversationResponseSchema")


@_attrs_define
class ConversationResponseSchema:
    """Pydantic schema for conversation response.

    Attributes:
        id (int):
        agent_id (int):
        created_by (UUID):
        subject (None | str | Unset):
        context (ConversationResponseSchemaContextType0 | None | Unset):
        created_at (datetime.datetime | None | Unset):
        updated_at (datetime.datetime | None | Unset):
        feedback_rate (int | None | Unset):
        is_bookmarked (bool | Unset): Whether the conversation is bookmarked. Bookmarked conversations are never purged
            by retention. Default: False.
        parent_conversation_id (int | None | Unset): ID of the parent conversation when this is a sub-agent
            conversation, otherwise null.
    """

    id: int
    agent_id: int
    created_by: UUID
    subject: None | str | Unset = UNSET
    context: ConversationResponseSchemaContextType0 | None | Unset = UNSET
    created_at: datetime.datetime | None | Unset = UNSET
    updated_at: datetime.datetime | None | Unset = UNSET
    feedback_rate: int | None | Unset = UNSET
    is_bookmarked: bool | Unset = False
    parent_conversation_id: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.conversation_response_schema_context_type_0 import (
            ConversationResponseSchemaContextType0,  # noqa: PLC0415
        )

        id = self.id

        agent_id = self.agent_id

        created_by = str(self.created_by)

        subject: None | str | Unset
        if isinstance(self.subject, Unset):
            subject = UNSET
        else:
            subject = self.subject

        context: dict[str, Any] | None | Unset
        if isinstance(self.context, Unset):
            context = UNSET
        elif isinstance(self.context, ConversationResponseSchemaContextType0):
            context = self.context.to_dict()
        else:
            context = self.context

        created_at: None | str | Unset
        if isinstance(self.created_at, Unset):
            created_at = UNSET
        elif isinstance(self.created_at, datetime.datetime):
            created_at = self.created_at.isoformat()
        else:
            created_at = self.created_at

        updated_at: None | str | Unset
        if isinstance(self.updated_at, Unset):
            updated_at = UNSET
        elif isinstance(self.updated_at, datetime.datetime):
            updated_at = self.updated_at.isoformat()
        else:
            updated_at = self.updated_at

        feedback_rate: int | None | Unset
        if isinstance(self.feedback_rate, Unset):
            feedback_rate = UNSET
        else:
            feedback_rate = self.feedback_rate

        is_bookmarked = self.is_bookmarked

        parent_conversation_id: int | None | Unset
        if isinstance(self.parent_conversation_id, Unset):
            parent_conversation_id = UNSET
        else:
            parent_conversation_id = self.parent_conversation_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "agent_id": agent_id,
                "created_by": created_by,
            }
        )
        if subject is not UNSET:
            field_dict["subject"] = subject
        if context is not UNSET:
            field_dict["context"] = context
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at
        if feedback_rate is not UNSET:
            field_dict["feedback_rate"] = feedback_rate
        if is_bookmarked is not UNSET:
            field_dict["is_bookmarked"] = is_bookmarked
        if parent_conversation_id is not UNSET:
            field_dict["parent_conversation_id"] = parent_conversation_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.conversation_response_schema_context_type_0 import (
            ConversationResponseSchemaContextType0,  # noqa: PLC0415
        )

        d = dict(src_dict)
        id = d.pop("id")

        agent_id = d.pop("agent_id")

        created_by = UUID(d.pop("created_by"))

        def _parse_subject(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        subject = _parse_subject(d.pop("subject", UNSET))

        def _parse_context(
            data: object,
        ) -> ConversationResponseSchemaContextType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                context_type_0 = ConversationResponseSchemaContextType0.from_dict(data)

                return context_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ConversationResponseSchemaContextType0 | None | Unset, data)

        context = _parse_context(d.pop("context", UNSET))

        def _parse_created_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                created_at_type_0 = datetime.datetime.fromisoformat(data)

                return created_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        created_at = _parse_created_at(d.pop("created_at", UNSET))

        def _parse_updated_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                updated_at_type_0 = datetime.datetime.fromisoformat(data)

                return updated_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        updated_at = _parse_updated_at(d.pop("updated_at", UNSET))

        def _parse_feedback_rate(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        feedback_rate = _parse_feedback_rate(d.pop("feedback_rate", UNSET))

        is_bookmarked = d.pop("is_bookmarked", UNSET)

        def _parse_parent_conversation_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        parent_conversation_id = _parse_parent_conversation_id(
            d.pop("parent_conversation_id", UNSET)
        )

        conversation_response_schema = cls(
            id=id,
            agent_id=agent_id,
            created_by=created_by,
            subject=subject,
            context=context,
            created_at=created_at,
            updated_at=updated_at,
            feedback_rate=feedback_rate,
            is_bookmarked=is_bookmarked,
            parent_conversation_id=parent_conversation_id,
        )

        conversation_response_schema.additional_properties = d
        return conversation_response_schema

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
