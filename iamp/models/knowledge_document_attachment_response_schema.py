from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="KnowledgeDocumentAttachmentResponseSchema")


@_attrs_define
class KnowledgeDocumentAttachmentResponseSchema:
    """An image or file attached to a document or skill.

    Attributes:
        id (UUID): Attachment id. The document's Markdown or the skill's instructions reference the attachment as
            `attachment:<id>`, e.g. `![Diagram](attachment:<id>)` for an inline image or `[Spec](attachment:<id>)` for a
            download link.
        original_filename (str):
        content_type (str): MIME type. For images it is the type read from the uploaded bytes, not the one the client
            declared.
        file_size (int): Size in bytes.
        url (str): Short-lived signed link that serves the attachment's bytes without a bearer token, so it can be used
            directly as an image source or download link. It expires, so don't store it: resolve `attachment:<id>`
            references to the URL returned with each read.
        created_at (datetime.datetime | None):
    """

    id: UUID
    original_filename: str
    content_type: str
    file_size: int
    url: str
    created_at: datetime.datetime | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        original_filename = self.original_filename

        content_type = self.content_type

        file_size = self.file_size

        url = self.url

        created_at: None | str
        if isinstance(self.created_at, datetime.datetime):
            created_at = self.created_at.isoformat()
        else:
            created_at = self.created_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "original_filename": original_filename,
                "content_type": content_type,
                "file_size": file_size,
                "url": url,
                "created_at": created_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        original_filename = d.pop("original_filename")

        content_type = d.pop("content_type")

        file_size = d.pop("file_size")

        url = d.pop("url")

        def _parse_created_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                created_at_type_0 = datetime.datetime.fromisoformat(data)

                return created_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        created_at = _parse_created_at(d.pop("created_at"))

        knowledge_document_attachment_response_schema = cls(
            id=id,
            original_filename=original_filename,
            content_type=content_type,
            file_size=file_size,
            url=url,
            created_at=created_at,
        )

        knowledge_document_attachment_response_schema.additional_properties = d
        return knowledge_document_attachment_response_schema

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
