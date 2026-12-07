from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.document_parse_status import DocumentParseStatus
from ..models.embedding_status import EmbeddingStatus
from ..models.version_status import VersionStatus

if TYPE_CHECKING:
    from ..models.knowledge_document_attachment_response_schema import (
        KnowledgeDocumentAttachmentResponseSchema,
    )
    from ..models.knowledge_document_response_schema_metadata_type_0 import (
        KnowledgeDocumentResponseSchemaMetadataType0,
    )
    from ..models.knowledge_node_user_schema import KnowledgeNodeUserSchema


T = TypeVar("T", bound="KnowledgeDocumentResponseSchema")


@_attrs_define
class KnowledgeDocumentResponseSchema:
    """Response schema for a document's full view (node metadata + body).

    The body shown is the published version's, or the latest draft's when nothing
    is published yet. `published_version_id` names the live version (null for a
    draft-only document); `version_number`/`status`/`embedding_status` describe
    the version whose body is returned, so a client can tell live from draft.
    `publish_error` is set when that version's last publish was abandoned and it
    was returned to an editable state — null whenever the last attempt succeeded
    or none has been made.

        Attributes:
            id (int):
            organisation_id (int):
            name (str):
            slug (None | str):
            parent_id (int | None):
            path (None | str):
            summary (None | str):
            citation_count (int):
            metadata (KnowledgeDocumentResponseSchemaMetadataType0 | None):
            markdown (str):
            source_file_id (None | UUID):
            parse_status (DocumentParseStatus): Lifecycle of a file-uploaded document's Markdown conversion.

                Inline-authored documents are `COMPLETED` on creation (nothing to parse).
                A file upload starts `PENDING`, moves to `PROCESSING` when the background
                task picks it up, then to a terminal `COMPLETED` or `FAILED`.
            parse_error (None | str):
            publish_error (None | str):
            published_version_id (int | None):
            version_number (int | None):
            status (None | VersionStatus):
            embedding_status (EmbeddingStatus | None):
            created_by (KnowledgeNodeUserSchema | None):
            updated_by (KnowledgeNodeUserSchema | None):
            created_at (datetime.datetime | None):
            updated_at (datetime.datetime | None):
            attachments (list[KnowledgeDocumentAttachmentResponseSchema]): Every image and file attached to the document,
                with signed URLs. Use them to render the `attachment:<id>` references in `markdown`. Attachments belong to the
                document, not to a version, so the same list comes back whichever version is shown.
    """

    id: int
    organisation_id: int
    name: str
    slug: None | str
    parent_id: int | None
    path: None | str
    summary: None | str
    citation_count: int
    metadata: KnowledgeDocumentResponseSchemaMetadataType0 | None
    markdown: str
    source_file_id: None | UUID
    parse_status: DocumentParseStatus
    parse_error: None | str
    publish_error: None | str
    published_version_id: int | None
    version_number: int | None
    status: None | VersionStatus
    embedding_status: EmbeddingStatus | None
    created_by: KnowledgeNodeUserSchema | None
    updated_by: KnowledgeNodeUserSchema | None
    created_at: datetime.datetime | None
    updated_at: datetime.datetime | None
    attachments: list[KnowledgeDocumentAttachmentResponseSchema]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.knowledge_document_response_schema_metadata_type_0 import (
            KnowledgeDocumentResponseSchemaMetadataType0,  # noqa: PLC0415
        )
        from ..models.knowledge_node_user_schema import KnowledgeNodeUserSchema  # noqa: PLC0415

        id = self.id

        organisation_id = self.organisation_id

        name = self.name

        slug: None | str
        slug = self.slug

        parent_id: int | None
        parent_id = self.parent_id

        path: None | str
        path = self.path

        summary: None | str
        summary = self.summary

        citation_count = self.citation_count

        metadata: dict[str, Any] | None
        if isinstance(self.metadata, KnowledgeDocumentResponseSchemaMetadataType0):
            metadata = self.metadata.to_dict()
        else:
            metadata = self.metadata

        markdown = self.markdown

        source_file_id: None | str
        if isinstance(self.source_file_id, UUID):
            source_file_id = str(self.source_file_id)
        else:
            source_file_id = self.source_file_id

        parse_status = self.parse_status.value

        parse_error: None | str
        parse_error = self.parse_error

        publish_error: None | str
        publish_error = self.publish_error

        published_version_id: int | None
        published_version_id = self.published_version_id

        version_number: int | None
        version_number = self.version_number

        status: None | str
        if isinstance(self.status, VersionStatus):
            status = self.status.value
        else:
            status = self.status

        embedding_status: None | str
        if isinstance(self.embedding_status, EmbeddingStatus):
            embedding_status = self.embedding_status.value
        else:
            embedding_status = self.embedding_status

        created_by: dict[str, Any] | None
        if isinstance(self.created_by, KnowledgeNodeUserSchema):
            created_by = self.created_by.to_dict()
        else:
            created_by = self.created_by

        updated_by: dict[str, Any] | None
        if isinstance(self.updated_by, KnowledgeNodeUserSchema):
            updated_by = self.updated_by.to_dict()
        else:
            updated_by = self.updated_by

        created_at: None | str
        if isinstance(self.created_at, datetime.datetime):
            created_at = self.created_at.isoformat()
        else:
            created_at = self.created_at

        updated_at: None | str
        if isinstance(self.updated_at, datetime.datetime):
            updated_at = self.updated_at.isoformat()
        else:
            updated_at = self.updated_at

        attachments = []
        for attachments_item_data in self.attachments:
            attachments_item = attachments_item_data.to_dict()
            attachments.append(attachments_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "organisation_id": organisation_id,
                "name": name,
                "slug": slug,
                "parent_id": parent_id,
                "path": path,
                "summary": summary,
                "citation_count": citation_count,
                "metadata": metadata,
                "markdown": markdown,
                "source_file_id": source_file_id,
                "parse_status": parse_status,
                "parse_error": parse_error,
                "publish_error": publish_error,
                "published_version_id": published_version_id,
                "version_number": version_number,
                "status": status,
                "embedding_status": embedding_status,
                "created_by": created_by,
                "updated_by": updated_by,
                "created_at": created_at,
                "updated_at": updated_at,
                "attachments": attachments,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.knowledge_document_attachment_response_schema import (
            KnowledgeDocumentAttachmentResponseSchema,  # noqa: PLC0415
        )
        from ..models.knowledge_document_response_schema_metadata_type_0 import (
            KnowledgeDocumentResponseSchemaMetadataType0,  # noqa: PLC0415
        )
        from ..models.knowledge_node_user_schema import KnowledgeNodeUserSchema  # noqa: PLC0415

        d = dict(src_dict)
        id = d.pop("id")

        organisation_id = d.pop("organisation_id")

        name = d.pop("name")

        def _parse_slug(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        slug = _parse_slug(d.pop("slug"))

        def _parse_parent_id(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        parent_id = _parse_parent_id(d.pop("parent_id"))

        def _parse_path(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        path = _parse_path(d.pop("path"))

        def _parse_summary(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        summary = _parse_summary(d.pop("summary"))

        citation_count = d.pop("citation_count")

        def _parse_metadata(
            data: object,
        ) -> KnowledgeDocumentResponseSchemaMetadataType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                metadata_type_0 = (
                    KnowledgeDocumentResponseSchemaMetadataType0.from_dict(data)
                )

                return metadata_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(KnowledgeDocumentResponseSchemaMetadataType0 | None, data)

        metadata = _parse_metadata(d.pop("metadata"))

        markdown = d.pop("markdown")

        def _parse_source_file_id(data: object) -> None | UUID:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                source_file_id_type_0 = UUID(data)

                return source_file_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | UUID, data)

        source_file_id = _parse_source_file_id(d.pop("source_file_id"))

        parse_status = DocumentParseStatus(d.pop("parse_status"))

        def _parse_parse_error(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        parse_error = _parse_parse_error(d.pop("parse_error"))

        def _parse_publish_error(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        publish_error = _parse_publish_error(d.pop("publish_error"))

        def _parse_published_version_id(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        published_version_id = _parse_published_version_id(
            d.pop("published_version_id")
        )

        def _parse_version_number(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        version_number = _parse_version_number(d.pop("version_number"))

        def _parse_status(data: object) -> None | VersionStatus:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                status_type_0 = VersionStatus(data)

                return status_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | VersionStatus, data)

        status = _parse_status(d.pop("status"))

        def _parse_embedding_status(data: object) -> EmbeddingStatus | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                embedding_status_type_0 = EmbeddingStatus(data)

                return embedding_status_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(EmbeddingStatus | None, data)

        embedding_status = _parse_embedding_status(d.pop("embedding_status"))

        def _parse_created_by(data: object) -> KnowledgeNodeUserSchema | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                created_by_type_0 = KnowledgeNodeUserSchema.from_dict(data)

                return created_by_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(KnowledgeNodeUserSchema | None, data)

        created_by = _parse_created_by(d.pop("created_by"))

        def _parse_updated_by(data: object) -> KnowledgeNodeUserSchema | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                updated_by_type_0 = KnowledgeNodeUserSchema.from_dict(data)

                return updated_by_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(KnowledgeNodeUserSchema | None, data)

        updated_by = _parse_updated_by(d.pop("updated_by"))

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

        def _parse_updated_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                updated_at_type_0 = datetime.datetime.fromisoformat(data)

                return updated_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        updated_at = _parse_updated_at(d.pop("updated_at"))

        attachments = []
        _attachments = d.pop("attachments")
        for attachments_item_data in _attachments:
            attachments_item = KnowledgeDocumentAttachmentResponseSchema.from_dict(
                attachments_item_data
            )

            attachments.append(attachments_item)

        knowledge_document_response_schema = cls(
            id=id,
            organisation_id=organisation_id,
            name=name,
            slug=slug,
            parent_id=parent_id,
            path=path,
            summary=summary,
            citation_count=citation_count,
            metadata=metadata,
            markdown=markdown,
            source_file_id=source_file_id,
            parse_status=parse_status,
            parse_error=parse_error,
            publish_error=publish_error,
            published_version_id=published_version_id,
            version_number=version_number,
            status=status,
            embedding_status=embedding_status,
            created_by=created_by,
            updated_by=updated_by,
            created_at=created_at,
            updated_at=updated_at,
            attachments=attachments,
        )

        knowledge_document_response_schema.additional_properties = d
        return knowledge_document_response_schema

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
