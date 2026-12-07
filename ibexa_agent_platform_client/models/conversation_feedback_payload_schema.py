from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.conversation_feedback_payload_schema_feedback_rate import (
    ConversationFeedbackPayloadSchemaFeedbackRate,
)

T = TypeVar("T", bound="ConversationFeedbackPayloadSchema")


@_attrs_define
class ConversationFeedbackPayloadSchema:
    """Pydantic schema for submitting conversation feedback.

    Attributes:
        feedback_rate (ConversationFeedbackPayloadSchemaFeedbackRate): Feedback rating: -1 (negative) or 1 (positive)
    """

    feedback_rate: ConversationFeedbackPayloadSchemaFeedbackRate
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        feedback_rate = self.feedback_rate.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "feedback_rate": feedback_rate,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        feedback_rate = ConversationFeedbackPayloadSchemaFeedbackRate(
            d.pop("feedback_rate")
        )

        conversation_feedback_payload_schema = cls(
            feedback_rate=feedback_rate,
        )

        conversation_feedback_payload_schema.additional_properties = d
        return conversation_feedback_payload_schema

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
