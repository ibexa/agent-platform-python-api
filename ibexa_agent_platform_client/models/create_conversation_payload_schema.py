from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.create_conversation_payload_schema_context_type_0 import (
        CreateConversationPayloadSchemaContextType0,
    )


T = TypeVar("T", bound="CreateConversationPayloadSchema")


@_attrs_define
class CreateConversationPayloadSchema:
    """Pydantic schema for creating a conversation shell.

    Creation no longer sends the first message — create the conversation, then
    send messages via ``POST /conversations/{id}/messages``.

    ``agent_id`` is optional.  When omitted (or explicitly ``null``) the service
    falls back to the organisation's default assistant agent.  If no default is
    configured a ``400 Bad Request`` is returned.

        Attributes:
            agent_id (int | None | Unset): ID of the agent for this conversation. Defaults to the organisation's default
                assistant agent when omitted.
            subject (None | str | Unset): Optional subject
            context (CreateConversationPayloadSchemaContextType0 | None | Unset): Optional context the assistant works
                within, as a free-form mapping (e.g. {"report_id": 67}).
    """

    agent_id: int | None | Unset = UNSET
    subject: None | str | Unset = UNSET
    context: CreateConversationPayloadSchemaContextType0 | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.create_conversation_payload_schema_context_type_0 import (
            CreateConversationPayloadSchemaContextType0,  # noqa: PLC0415
        )

        agent_id: int | None | Unset
        if isinstance(self.agent_id, Unset):
            agent_id = UNSET
        else:
            agent_id = self.agent_id

        subject: None | str | Unset
        if isinstance(self.subject, Unset):
            subject = UNSET
        else:
            subject = self.subject

        context: dict[str, Any] | None | Unset
        if isinstance(self.context, Unset):
            context = UNSET
        elif isinstance(self.context, CreateConversationPayloadSchemaContextType0):
            context = self.context.to_dict()
        else:
            context = self.context

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if agent_id is not UNSET:
            field_dict["agent_id"] = agent_id
        if subject is not UNSET:
            field_dict["subject"] = subject
        if context is not UNSET:
            field_dict["context"] = context

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.create_conversation_payload_schema_context_type_0 import (
            CreateConversationPayloadSchemaContextType0,  # noqa: PLC0415
        )

        d = dict(src_dict)

        def _parse_agent_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        agent_id = _parse_agent_id(d.pop("agent_id", UNSET))

        def _parse_subject(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        subject = _parse_subject(d.pop("subject", UNSET))

        def _parse_context(
            data: object,
        ) -> CreateConversationPayloadSchemaContextType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                context_type_0 = CreateConversationPayloadSchemaContextType0.from_dict(
                    data
                )

                return context_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                CreateConversationPayloadSchemaContextType0 | None | Unset, data
            )

        context = _parse_context(d.pop("context", UNSET))

        create_conversation_payload_schema = cls(
            agent_id=agent_id,
            subject=subject,
            context=context,
        )

        create_conversation_payload_schema.additional_properties = d
        return create_conversation_payload_schema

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
