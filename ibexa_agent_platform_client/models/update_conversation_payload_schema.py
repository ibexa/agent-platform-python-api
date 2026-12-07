from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.update_conversation_payload_schema_context_type_0 import (
        UpdateConversationPayloadSchemaContextType0,
    )


T = TypeVar("T", bound="UpdateConversationPayloadSchema")


@_attrs_define
class UpdateConversationPayloadSchema:
    """Pydantic schema for updating a conversation's editable metadata.

    Fields are applied with PATCH semantics: an omitted field is left unchanged,
    while a field sent as ``null`` clears the stored value. ``context`` fully
    replaces the stored mapping (no deep merge).

        Attributes:
            subject (None | str | Unset): Optional subject
            context (None | Unset | UpdateConversationPayloadSchemaContextType0): Context the assistant works within, as a
                free-form mapping (e.g. {"report_id": 67}). Replaces the stored context.
    """

    subject: None | str | Unset = UNSET
    context: None | Unset | UpdateConversationPayloadSchemaContextType0 = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.update_conversation_payload_schema_context_type_0 import (
            UpdateConversationPayloadSchemaContextType0,  # noqa: PLC0415
        )

        subject: None | str | Unset
        if isinstance(self.subject, Unset):
            subject = UNSET
        else:
            subject = self.subject

        context: dict[str, Any] | None | Unset
        if isinstance(self.context, Unset):
            context = UNSET
        elif isinstance(self.context, UpdateConversationPayloadSchemaContextType0):
            context = self.context.to_dict()
        else:
            context = self.context

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if subject is not UNSET:
            field_dict["subject"] = subject
        if context is not UNSET:
            field_dict["context"] = context

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.update_conversation_payload_schema_context_type_0 import (
            UpdateConversationPayloadSchemaContextType0,  # noqa: PLC0415
        )

        d = dict(src_dict)

        def _parse_subject(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        subject = _parse_subject(d.pop("subject", UNSET))

        def _parse_context(
            data: object,
        ) -> None | Unset | UpdateConversationPayloadSchemaContextType0:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                context_type_0 = UpdateConversationPayloadSchemaContextType0.from_dict(
                    data
                )

                return context_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                None | Unset | UpdateConversationPayloadSchemaContextType0, data
            )

        context = _parse_context(d.pop("context", UNSET))

        update_conversation_payload_schema = cls(
            subject=subject,
            context=context,
        )

        update_conversation_payload_schema.additional_properties = d
        return update_conversation_payload_schema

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
