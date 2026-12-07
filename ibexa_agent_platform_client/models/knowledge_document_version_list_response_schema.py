from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.knowledge_document_version_summary_response_schema import (
        KnowledgeDocumentVersionSummaryResponseSchema,
    )


T = TypeVar("T", bound="KnowledgeDocumentVersionListResponseSchema")


@_attrs_define
class KnowledgeDocumentVersionListResponseSchema:
    """A document's version history plus which version is currently live.

    Attributes:
        versions (list[KnowledgeDocumentVersionSummaryResponseSchema]):
        published_version_id (int | None):
    """

    versions: list[KnowledgeDocumentVersionSummaryResponseSchema]
    published_version_id: int | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        versions = []
        for versions_item_data in self.versions:
            versions_item = versions_item_data.to_dict()
            versions.append(versions_item)

        published_version_id: int | None
        published_version_id = self.published_version_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "versions": versions,
                "published_version_id": published_version_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.knowledge_document_version_summary_response_schema import (
            KnowledgeDocumentVersionSummaryResponseSchema,  # noqa: PLC0415
        )

        d = dict(src_dict)
        versions = []
        _versions = d.pop("versions")
        for versions_item_data in _versions:
            versions_item = KnowledgeDocumentVersionSummaryResponseSchema.from_dict(
                versions_item_data
            )

            versions.append(versions_item)

        def _parse_published_version_id(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        published_version_id = _parse_published_version_id(
            d.pop("published_version_id")
        )

        knowledge_document_version_list_response_schema = cls(
            versions=versions,
            published_version_id=published_version_id,
        )

        knowledge_document_version_list_response_schema.additional_properties = d
        return knowledge_document_version_list_response_schema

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
