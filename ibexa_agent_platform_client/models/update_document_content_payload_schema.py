from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="UpdateDocumentContentPayloadSchema")


@_attrs_define
class UpdateDocumentContentPayloadSchema:
    """Request schema for replacing a document's body.

    PUT semantics — the body is replaced wholesale; an empty payload clears it
    (an empty document is allowed). Only valid for `document` nodes.

        Attributes:
            markdown (str | Unset):  Default: ''.
            source_file_id (None | Unset | UUID):
    """

    markdown: str | Unset = ""
    source_file_id: None | Unset | UUID = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        markdown = self.markdown

        source_file_id: None | str | Unset
        if isinstance(self.source_file_id, Unset):
            source_file_id = UNSET
        elif isinstance(self.source_file_id, UUID):
            source_file_id = str(self.source_file_id)
        else:
            source_file_id = self.source_file_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if markdown is not UNSET:
            field_dict["markdown"] = markdown
        if source_file_id is not UNSET:
            field_dict["source_file_id"] = source_file_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        markdown = d.pop("markdown", UNSET)

        def _parse_source_file_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                source_file_id_type_0 = UUID(data)

                return source_file_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        source_file_id = _parse_source_file_id(d.pop("source_file_id", UNSET))

        update_document_content_payload_schema = cls(
            markdown=markdown,
            source_file_id=source_file_id,
        )

        update_document_content_payload_schema.additional_properties = d
        return update_document_content_payload_schema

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
