from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="FileResponseSchema")


@_attrs_define
class FileResponseSchema:
    """Pydantic schema for uploaded file response.

    Attributes:
        uuid (UUID):
        organisation_id (int):
        conversation_id (int):
        original_filename (str):
        content_type (str):
        file_size (int):
        created_by (UUID):
        message_id (int | None | Unset):
        created_at (datetime.datetime | None | Unset):
    """

    uuid: UUID
    organisation_id: int
    conversation_id: int
    original_filename: str
    content_type: str
    file_size: int
    created_by: UUID
    message_id: int | None | Unset = UNSET
    created_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        uuid = str(self.uuid)

        organisation_id = self.organisation_id

        conversation_id = self.conversation_id

        original_filename = self.original_filename

        content_type = self.content_type

        file_size = self.file_size

        created_by = str(self.created_by)

        message_id: int | None | Unset
        if isinstance(self.message_id, Unset):
            message_id = UNSET
        else:
            message_id = self.message_id

        created_at: None | str | Unset
        if isinstance(self.created_at, Unset):
            created_at = UNSET
        elif isinstance(self.created_at, datetime.datetime):
            created_at = self.created_at.isoformat()
        else:
            created_at = self.created_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "uuid": uuid,
                "organisation_id": organisation_id,
                "conversation_id": conversation_id,
                "original_filename": original_filename,
                "content_type": content_type,
                "file_size": file_size,
                "created_by": created_by,
            }
        )
        if message_id is not UNSET:
            field_dict["message_id"] = message_id
        if created_at is not UNSET:
            field_dict["created_at"] = created_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        uuid = UUID(d.pop("uuid"))

        organisation_id = d.pop("organisation_id")

        conversation_id = d.pop("conversation_id")

        original_filename = d.pop("original_filename")

        content_type = d.pop("content_type")

        file_size = d.pop("file_size")

        created_by = UUID(d.pop("created_by"))

        def _parse_message_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        message_id = _parse_message_id(d.pop("message_id", UNSET))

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

        file_response_schema = cls(
            uuid=uuid,
            organisation_id=organisation_id,
            conversation_id=conversation_id,
            original_filename=original_filename,
            content_type=content_type,
            file_size=file_size,
            created_by=created_by,
            message_id=message_id,
            created_at=created_at,
        )

        file_response_schema.additional_properties = d
        return file_response_schema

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
