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
    from ..models.knowledge_node_user_schema import KnowledgeNodeUserSchema


T = TypeVar("T", bound="KnowledgeDocumentVersionResponseSchema")


@_attrs_define
class KnowledgeDocumentVersionResponseSchema:
    """A single version's full view — the history-row metadata plus the body.

    Attributes:
        id (int):
        version_number (int):
        status (VersionStatus): Publication state of a single knowledge-document version.

            A version is created `DRAFT` (editable, not live). Requesting publication
            moves it to `PUBLISHING` (edit-locked) while its chunks are embedded; once
            the embeddings are ready the pointer flip marks it `PUBLISHED` and the
            previously published version becomes `ARCHIVED`. A rollback re-publishes an
            `ARCHIVED` version through the same `PUBLISHING` state. A failed go-live
            returns the version to its pre-attempt state: a failed publish reverts to
            `DRAFT`, a failed rollback reverts to `ARCHIVED` (see `PublishOrigin`).

            Legal transitions are enforced by the `KnowledgeDocumentVersion` entity (its
            status setter is a state machine); this enum only names the states. Only
            `knowledge_document.published_version_id` decides what retrieval serves —
            the status is descriptive history metadata for the UI.
        name (str):
        source_file_id (None | UUID):
        parse_status (DocumentParseStatus): Lifecycle of a file-uploaded document's Markdown conversion.

            Inline-authored documents are `COMPLETED` on creation (nothing to parse).
            A file upload starts `PENDING`, moves to `PROCESSING` when the background
            task picks it up, then to a terminal `COMPLETED` or `FAILED`.
        embedding_status (EmbeddingStatus): Progress of embedding a version's chunks under the org's current model.

            Informational only: retrieval never depends on it (search joins the actual
            embedding rows, so an unembedded version simply yields no hits). `PENDING`
            until a publish embeds the version, `READY` once every chunk is embedded,
            `FAILED` if embedding gave up (the version then reverts to draft).
        published_at (datetime.datetime | None):
        publish_error (None | str):
        created_by (KnowledgeNodeUserSchema | None):
        created_at (datetime.datetime | None):
        updated_at (datetime.datetime | None):
        document_id (int):
        node_id (int):
        markdown (str):
        parse_error (None | str):
        updated_by (KnowledgeNodeUserSchema | None):
        attachments (list[KnowledgeDocumentAttachmentResponseSchema]): Every image and file attached to the document,
            with signed URLs. Use them to render the `attachment:<id>` references in `markdown`. Attachments belong to the
            document, not to a version, so the same list comes back whichever version is shown.
    """

    id: int
    version_number: int
    status: VersionStatus
    name: str
    source_file_id: None | UUID
    parse_status: DocumentParseStatus
    embedding_status: EmbeddingStatus
    published_at: datetime.datetime | None
    publish_error: None | str
    created_by: KnowledgeNodeUserSchema | None
    created_at: datetime.datetime | None
    updated_at: datetime.datetime | None
    document_id: int
    node_id: int
    markdown: str
    parse_error: None | str
    updated_by: KnowledgeNodeUserSchema | None
    attachments: list[KnowledgeDocumentAttachmentResponseSchema]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.knowledge_node_user_schema import KnowledgeNodeUserSchema  # noqa: PLC0415

        id = self.id

        version_number = self.version_number

        status = self.status.value

        name = self.name

        source_file_id: None | str
        if isinstance(self.source_file_id, UUID):
            source_file_id = str(self.source_file_id)
        else:
            source_file_id = self.source_file_id

        parse_status = self.parse_status.value

        embedding_status = self.embedding_status.value

        published_at: None | str
        if isinstance(self.published_at, datetime.datetime):
            published_at = self.published_at.isoformat()
        else:
            published_at = self.published_at

        publish_error: None | str
        publish_error = self.publish_error

        created_by: dict[str, Any] | None
        if isinstance(self.created_by, KnowledgeNodeUserSchema):
            created_by = self.created_by.to_dict()
        else:
            created_by = self.created_by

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

        document_id = self.document_id

        node_id = self.node_id

        markdown = self.markdown

        parse_error: None | str
        parse_error = self.parse_error

        updated_by: dict[str, Any] | None
        if isinstance(self.updated_by, KnowledgeNodeUserSchema):
            updated_by = self.updated_by.to_dict()
        else:
            updated_by = self.updated_by

        attachments = []
        for attachments_item_data in self.attachments:
            attachments_item = attachments_item_data.to_dict()
            attachments.append(attachments_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "version_number": version_number,
                "status": status,
                "name": name,
                "source_file_id": source_file_id,
                "parse_status": parse_status,
                "embedding_status": embedding_status,
                "published_at": published_at,
                "publish_error": publish_error,
                "created_by": created_by,
                "created_at": created_at,
                "updated_at": updated_at,
                "document_id": document_id,
                "node_id": node_id,
                "markdown": markdown,
                "parse_error": parse_error,
                "updated_by": updated_by,
                "attachments": attachments,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.knowledge_document_attachment_response_schema import (
            KnowledgeDocumentAttachmentResponseSchema,  # noqa: PLC0415
        )
        from ..models.knowledge_node_user_schema import KnowledgeNodeUserSchema  # noqa: PLC0415

        d = dict(src_dict)
        id = d.pop("id")

        version_number = d.pop("version_number")

        status = VersionStatus(d.pop("status"))

        name = d.pop("name")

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

        embedding_status = EmbeddingStatus(d.pop("embedding_status"))

        def _parse_published_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                published_at_type_0 = datetime.datetime.fromisoformat(data)

                return published_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        published_at = _parse_published_at(d.pop("published_at"))

        def _parse_publish_error(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        publish_error = _parse_publish_error(d.pop("publish_error"))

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

        document_id = d.pop("document_id")

        node_id = d.pop("node_id")

        markdown = d.pop("markdown")

        def _parse_parse_error(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        parse_error = _parse_parse_error(d.pop("parse_error"))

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

        attachments = []
        _attachments = d.pop("attachments")
        for attachments_item_data in _attachments:
            attachments_item = KnowledgeDocumentAttachmentResponseSchema.from_dict(
                attachments_item_data
            )

            attachments.append(attachments_item)

        knowledge_document_version_response_schema = cls(
            id=id,
            version_number=version_number,
            status=status,
            name=name,
            source_file_id=source_file_id,
            parse_status=parse_status,
            embedding_status=embedding_status,
            published_at=published_at,
            publish_error=publish_error,
            created_by=created_by,
            created_at=created_at,
            updated_at=updated_at,
            document_id=document_id,
            node_id=node_id,
            markdown=markdown,
            parse_error=parse_error,
            updated_by=updated_by,
            attachments=attachments,
        )

        knowledge_document_version_response_schema.additional_properties = d
        return knowledge_document_version_response_schema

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
