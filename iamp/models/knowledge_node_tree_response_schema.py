from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.node_type import NodeType
from ..models.version_status import VersionStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.knowledge_node_tree_response_schema_name_translations_type_0 import (
        KnowledgeNodeTreeResponseSchemaNameTranslationsType0,
    )
    from ..models.knowledge_node_user_schema import KnowledgeNodeUserSchema


T = TypeVar("T", bound="KnowledgeNodeTreeResponseSchema")


@_attrs_define
class KnowledgeNodeTreeResponseSchema:
    """Recursive response schema for a node hierarchy (tree view).

    Deliberately narrower than `KnowledgeNodeResponseSchema`: this is a structure
    view covering a whole organisation, so per-node payload multiplies across every
    node in the tree. Audit fields are left out for that reason and `metadata` is
    too — read it per node from the get-node endpoint.

        Attributes:
            id (int):
            organisation_id (int):
            node_type (NodeType): The node-type discriminator — the single extension point for new types.

                The CTI design keeps adding types additive: each type has its own detail
                table next to `knowledge_node`.
            name (str):
            slug (None | str):
            parent_id (int | None):
            path (None | str):
            summary (None | str):
            citation_count (int):
            status (None | VersionStatus):
            created_by (KnowledgeNodeUserSchema | None):
            updated_by (KnowledgeNodeUserSchema | None):
            created_at (datetime.datetime | None):
            updated_at (datetime.datetime | None):
            children (list[KnowledgeNodeTreeResponseSchema]):
            name_translations (KnowledgeNodeTreeResponseSchemaNameTranslationsType0 | None | Unset): Per-language display-
                name overrides (ISO 639-1 keys), for the two system-managed root folders only — null for every other node.
                `name` always stays the canonical English string; the caller decides which (if any) of these to show.
    """

    id: int
    organisation_id: int
    node_type: NodeType
    name: str
    slug: None | str
    parent_id: int | None
    path: None | str
    summary: None | str
    citation_count: int
    status: None | VersionStatus
    created_by: KnowledgeNodeUserSchema | None
    updated_by: KnowledgeNodeUserSchema | None
    created_at: datetime.datetime | None
    updated_at: datetime.datetime | None
    children: list[KnowledgeNodeTreeResponseSchema]
    name_translations: (
        KnowledgeNodeTreeResponseSchemaNameTranslationsType0 | None | Unset
    ) = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.knowledge_node_tree_response_schema_name_translations_type_0 import (
            KnowledgeNodeTreeResponseSchemaNameTranslationsType0,  # noqa: PLC0415
        )
        from ..models.knowledge_node_user_schema import KnowledgeNodeUserSchema  # noqa: PLC0415

        id = self.id

        organisation_id = self.organisation_id

        node_type = self.node_type.value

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

        status: None | str
        if isinstance(self.status, VersionStatus):
            status = self.status.value
        else:
            status = self.status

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

        children = []
        for children_item_data in self.children:
            children_item = children_item_data.to_dict()
            children.append(children_item)

        name_translations: dict[str, Any] | None | Unset
        if isinstance(self.name_translations, Unset):
            name_translations = UNSET
        elif isinstance(
            self.name_translations, KnowledgeNodeTreeResponseSchemaNameTranslationsType0
        ):
            name_translations = self.name_translations.to_dict()
        else:
            name_translations = self.name_translations

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "organisation_id": organisation_id,
                "node_type": node_type,
                "name": name,
                "slug": slug,
                "parent_id": parent_id,
                "path": path,
                "summary": summary,
                "citation_count": citation_count,
                "status": status,
                "created_by": created_by,
                "updated_by": updated_by,
                "created_at": created_at,
                "updated_at": updated_at,
                "children": children,
            }
        )
        if name_translations is not UNSET:
            field_dict["name_translations"] = name_translations

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.knowledge_node_tree_response_schema_name_translations_type_0 import (
            KnowledgeNodeTreeResponseSchemaNameTranslationsType0,  # noqa: PLC0415
        )
        from ..models.knowledge_node_user_schema import KnowledgeNodeUserSchema  # noqa: PLC0415

        d = dict(src_dict)
        id = d.pop("id")

        organisation_id = d.pop("organisation_id")

        node_type = NodeType(d.pop("node_type"))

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

        children = []
        _children = d.pop("children")
        for children_item_data in _children:
            children_item = KnowledgeNodeTreeResponseSchema.from_dict(
                children_item_data
            )

            children.append(children_item)

        def _parse_name_translations(
            data: object,
        ) -> KnowledgeNodeTreeResponseSchemaNameTranslationsType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                name_translations_type_0 = (
                    KnowledgeNodeTreeResponseSchemaNameTranslationsType0.from_dict(data)
                )

                return name_translations_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                KnowledgeNodeTreeResponseSchemaNameTranslationsType0 | None | Unset,
                data,
            )

        name_translations = _parse_name_translations(d.pop("name_translations", UNSET))

        knowledge_node_tree_response_schema = cls(
            id=id,
            organisation_id=organisation_id,
            node_type=node_type,
            name=name,
            slug=slug,
            parent_id=parent_id,
            path=path,
            summary=summary,
            citation_count=citation_count,
            status=status,
            created_by=created_by,
            updated_by=updated_by,
            created_at=created_at,
            updated_at=updated_at,
            children=children,
            name_translations=name_translations,
        )

        knowledge_node_tree_response_schema.additional_properties = d
        return knowledge_node_tree_response_schema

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
