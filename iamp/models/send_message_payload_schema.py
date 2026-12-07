from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.response_format import ResponseFormat
from ..types import UNSET, Unset

T = TypeVar("T", bound="SendMessagePayloadSchema")


@_attrs_define
class SendMessagePayloadSchema:
    """Pydantic schema for sending a message to a conversation.

    Attributes:
        content (str | Unset): Message content to add to conversation Default: ''.
        file_ids (list[UUID] | Unset): IDs of files previously uploaded to this conversation to attach to the message
        response_format (ResponseFormat | Unset): The shape an agent run is asked to answer in.

            `TEXT` is prose written for a person reading it; `JSON` is a structured
            object for a caller that parses it. Which one a run uses is decided when the
            execution is created and recorded on it, so the stored result can always be
            read back the way it was produced.

            Lives in `common` rather than next to either entity that carries it:
            `domain.execution` already imports `domain.trigger`, so putting this in
            either package would make the other's import cycle.
    """

    content: str | Unset = ""
    file_ids: list[UUID] | Unset = UNSET
    response_format: ResponseFormat | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        content = self.content

        file_ids: list[str] | Unset = UNSET
        if not isinstance(self.file_ids, Unset):
            file_ids = []
            for file_ids_item_data in self.file_ids:
                file_ids_item = str(file_ids_item_data)
                file_ids.append(file_ids_item)

        response_format: str | Unset = UNSET
        if not isinstance(self.response_format, Unset):
            response_format = self.response_format.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if content is not UNSET:
            field_dict["content"] = content
        if file_ids is not UNSET:
            field_dict["file_ids"] = file_ids
        if response_format is not UNSET:
            field_dict["response_format"] = response_format

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        content = d.pop("content", UNSET)

        _file_ids = d.pop("file_ids", UNSET)
        file_ids: list[UUID] | Unset = UNSET
        if _file_ids is not UNSET:
            file_ids = []
            for file_ids_item_data in _file_ids:
                file_ids_item = UUID(file_ids_item_data)

                file_ids.append(file_ids_item)

        _response_format = d.pop("response_format", UNSET)
        response_format: ResponseFormat | Unset
        if isinstance(_response_format, Unset):
            response_format = UNSET
        else:
            response_format = ResponseFormat(_response_format)

        send_message_payload_schema = cls(
            content=content,
            file_ids=file_ids,
            response_format=response_format,
        )

        send_message_payload_schema.additional_properties = d
        return send_message_payload_schema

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
