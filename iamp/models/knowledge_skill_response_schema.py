from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.version_status import VersionStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.knowledge_document_attachment_response_schema import (
        KnowledgeDocumentAttachmentResponseSchema,
    )
    from ..models.knowledge_node_user_schema import KnowledgeNodeUserSchema


T = TypeVar("T", bound="KnowledgeSkillResponseSchema")


@_attrs_define
class KnowledgeSkillResponseSchema:
    """A skill's full view: the node plus one version's content.

    Attributes:
        id (int | None):
        organisation_id (int):
        name (str): The identifier agents activate the skill by.
        slug (None | str):
        parent_id (int | None):
        path (None | str):
        description (str): What the skill does and when to use it: the only text an agent reads before deciding to
            activate the skill. Required to publish.
        tags (list[str]):
        instructions (str): The Markdown instructions an agent follows once it activates the skill. Required to publish.
            Link a file attached to the skill as `attachment:<id>`, e.g. `[Template](attachment:<id>)`; an agent reads the
            attachments the published instructions link.
        version_id (int | None): The version whose content is shown.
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
        published_version_id (int | None): The version agents are served; null until first published.
        draft_version_id (int | None): The open draft, if unpublished changes are waiting.
        attachments (list[KnowledgeDocumentAttachmentResponseSchema] | Unset): Every file attached to the skill, oldest
            first, with signed URLs. Not versioned: a version uses the ones its instructions link.
        created_by (KnowledgeNodeUserSchema | None | Unset):
        updated_by (KnowledgeNodeUserSchema | None | Unset):
        created_at (datetime.datetime | None | Unset):
        updated_at (datetime.datetime | None | Unset):
    """

    id: int | None
    organisation_id: int
    name: str
    slug: None | str
    parent_id: int | None
    path: None | str
    description: str
    tags: list[str]
    instructions: str
    version_id: int | None
    version_number: int
    status: VersionStatus
    published_version_id: int | None
    draft_version_id: int | None
    attachments: list[KnowledgeDocumentAttachmentResponseSchema] | Unset = UNSET
    created_by: KnowledgeNodeUserSchema | None | Unset = UNSET
    updated_by: KnowledgeNodeUserSchema | None | Unset = UNSET
    created_at: datetime.datetime | None | Unset = UNSET
    updated_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.knowledge_node_user_schema import KnowledgeNodeUserSchema  # noqa: PLC0415

        id: int | None
        id = self.id

        organisation_id = self.organisation_id

        name = self.name

        slug: None | str
        slug = self.slug

        parent_id: int | None
        parent_id = self.parent_id

        path: None | str
        path = self.path

        description = self.description

        tags = self.tags

        instructions = self.instructions

        version_id: int | None
        version_id = self.version_id

        version_number = self.version_number

        status = self.status.value

        published_version_id: int | None
        published_version_id = self.published_version_id

        draft_version_id: int | None
        draft_version_id = self.draft_version_id

        attachments: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.attachments, Unset):
            attachments = []
            for attachments_item_data in self.attachments:
                attachments_item = attachments_item_data.to_dict()
                attachments.append(attachments_item)

        created_by: dict[str, Any] | None | Unset
        if isinstance(self.created_by, Unset):
            created_by = UNSET
        elif isinstance(self.created_by, KnowledgeNodeUserSchema):
            created_by = self.created_by.to_dict()
        else:
            created_by = self.created_by

        updated_by: dict[str, Any] | None | Unset
        if isinstance(self.updated_by, Unset):
            updated_by = UNSET
        elif isinstance(self.updated_by, KnowledgeNodeUserSchema):
            updated_by = self.updated_by.to_dict()
        else:
            updated_by = self.updated_by

        created_at: None | str | Unset
        if isinstance(self.created_at, Unset):
            created_at = UNSET
        elif isinstance(self.created_at, datetime.datetime):
            created_at = self.created_at.isoformat()
        else:
            created_at = self.created_at

        updated_at: None | str | Unset
        if isinstance(self.updated_at, Unset):
            updated_at = UNSET
        elif isinstance(self.updated_at, datetime.datetime):
            updated_at = self.updated_at.isoformat()
        else:
            updated_at = self.updated_at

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
                "description": description,
                "tags": tags,
                "instructions": instructions,
                "version_id": version_id,
                "version_number": version_number,
                "status": status,
                "published_version_id": published_version_id,
                "draft_version_id": draft_version_id,
            }
        )
        if attachments is not UNSET:
            field_dict["attachments"] = attachments
        if created_by is not UNSET:
            field_dict["created_by"] = created_by
        if updated_by is not UNSET:
            field_dict["updated_by"] = updated_by
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.knowledge_document_attachment_response_schema import (
            KnowledgeDocumentAttachmentResponseSchema,  # noqa: PLC0415
        )
        from ..models.knowledge_node_user_schema import KnowledgeNodeUserSchema  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_id(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        id = _parse_id(d.pop("id"))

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

        description = d.pop("description")

        tags = cast(list[str], d.pop("tags"))

        instructions = d.pop("instructions")

        def _parse_version_id(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        version_id = _parse_version_id(d.pop("version_id"))

        version_number = d.pop("version_number")

        status = VersionStatus(d.pop("status"))

        def _parse_published_version_id(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        published_version_id = _parse_published_version_id(
            d.pop("published_version_id")
        )

        def _parse_draft_version_id(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        draft_version_id = _parse_draft_version_id(d.pop("draft_version_id"))

        _attachments = d.pop("attachments", UNSET)
        attachments: list[KnowledgeDocumentAttachmentResponseSchema] | Unset = UNSET
        if _attachments is not UNSET:
            attachments = []
            for attachments_item_data in _attachments:
                attachments_item = KnowledgeDocumentAttachmentResponseSchema.from_dict(
                    attachments_item_data
                )

                attachments.append(attachments_item)

        def _parse_created_by(data: object) -> KnowledgeNodeUserSchema | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                created_by_type_0 = KnowledgeNodeUserSchema.from_dict(data)

                return created_by_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(KnowledgeNodeUserSchema | None | Unset, data)

        created_by = _parse_created_by(d.pop("created_by", UNSET))

        def _parse_updated_by(data: object) -> KnowledgeNodeUserSchema | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                updated_by_type_0 = KnowledgeNodeUserSchema.from_dict(data)

                return updated_by_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(KnowledgeNodeUserSchema | None | Unset, data)

        updated_by = _parse_updated_by(d.pop("updated_by", UNSET))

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

        def _parse_updated_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                updated_at_type_0 = datetime.datetime.fromisoformat(data)

                return updated_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        updated_at = _parse_updated_at(d.pop("updated_at", UNSET))

        knowledge_skill_response_schema = cls(
            id=id,
            organisation_id=organisation_id,
            name=name,
            slug=slug,
            parent_id=parent_id,
            path=path,
            description=description,
            tags=tags,
            instructions=instructions,
            version_id=version_id,
            version_number=version_number,
            status=status,
            published_version_id=published_version_id,
            draft_version_id=draft_version_id,
            attachments=attachments,
            created_by=created_by,
            updated_by=updated_by,
            created_at=created_at,
            updated_at=updated_at,
        )

        knowledge_skill_response_schema.additional_properties = d
        return knowledge_skill_response_schema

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
