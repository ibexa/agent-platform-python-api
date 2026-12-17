from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.node_type import NodeType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.create_node_payload_schema_metadata_type_0 import (
        CreateNodePayloadSchemaMetadataType0,
    )


T = TypeVar("T", bound="CreateNodePayloadSchema")


@_attrs_define
class CreateNodePayloadSchema:
    """Request schema for creating a knowledge-base node.

    `markdown` / `source_file_id` apply to `document` nodes and
    `description` / `tags` / `instructions` to `skill` nodes; for any other node
    type they must be omitted (validation fails if provided). `summary` and
    `metadata` apply to every node type. Tenancy comes from the authenticated
    caller, not the payload.

        Attributes:
            node_type (NodeType): The node-type discriminator — the single extension point for new types.

                The CTI design keeps adding types additive: each type has its own detail
                table next to `knowledge_node`.
            name (str): The node's name. For a skill it is the identifier agents activate it by: lowercase letters, digits
                and single hyphens, at most 64 characters, unique among the organisation's skills.
            parent_id (int | None | Unset):
            markdown (str | Unset):  Default: ''.
            source_file_id (None | Unset | UUID):
            description (str | Unset): Skills only. What the skill does and when to use it: the only text an agent reads
                before deciding to activate the skill. Default: ''.
            tags (list[str] | Unset): Skills only. Labels for finding the skill; trimmed, lowercased and de-duplicated, then
                at most 20.
            instructions (None | str | Unset): Skills only. The Markdown instructions an agent follows once it activates the
                skill. Omit it to start from the instructions template.
            summary (None | str | Unset): Optional free-text summary of the node. Applies to folders and documents; a blank
                value is stored as no summary.
            metadata (CreateNodePayloadSchemaMetadataType0 | None | Unset): Free-form JSON object of the caller's own keys
                and values — anything the organisation wants to record against the node (owner, department, retention class,
                external ids). Must be an object, not an array or a scalar; at most 64 top-level keys and 16384 bytes once
                serialized. An empty object is stored as no metadata.
    """

    node_type: NodeType
    name: str
    parent_id: int | None | Unset = UNSET
    markdown: str | Unset = ""
    source_file_id: None | Unset | UUID = UNSET
    description: str | Unset = ""
    tags: list[str] | Unset = UNSET
    instructions: None | str | Unset = UNSET
    summary: None | str | Unset = UNSET
    metadata: CreateNodePayloadSchemaMetadataType0 | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.create_node_payload_schema_metadata_type_0 import (
            CreateNodePayloadSchemaMetadataType0,  # noqa: PLC0415
        )

        node_type = self.node_type.value

        name = self.name

        parent_id: int | None | Unset
        if isinstance(self.parent_id, Unset):
            parent_id = UNSET
        else:
            parent_id = self.parent_id

        markdown = self.markdown

        source_file_id: None | str | Unset
        if isinstance(self.source_file_id, Unset):
            source_file_id = UNSET
        elif isinstance(self.source_file_id, UUID):
            source_file_id = str(self.source_file_id)
        else:
            source_file_id = self.source_file_id

        description = self.description

        tags: list[str] | Unset = UNSET
        if not isinstance(self.tags, Unset):
            tags = self.tags

        instructions: None | str | Unset
        if isinstance(self.instructions, Unset):
            instructions = UNSET
        else:
            instructions = self.instructions

        summary: None | str | Unset
        if isinstance(self.summary, Unset):
            summary = UNSET
        else:
            summary = self.summary

        metadata: dict[str, Any] | None | Unset
        if isinstance(self.metadata, Unset):
            metadata = UNSET
        elif isinstance(self.metadata, CreateNodePayloadSchemaMetadataType0):
            metadata = self.metadata.to_dict()
        else:
            metadata = self.metadata

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "node_type": node_type,
                "name": name,
            }
        )
        if parent_id is not UNSET:
            field_dict["parent_id"] = parent_id
        if markdown is not UNSET:
            field_dict["markdown"] = markdown
        if source_file_id is not UNSET:
            field_dict["source_file_id"] = source_file_id
        if description is not UNSET:
            field_dict["description"] = description
        if tags is not UNSET:
            field_dict["tags"] = tags
        if instructions is not UNSET:
            field_dict["instructions"] = instructions
        if summary is not UNSET:
            field_dict["summary"] = summary
        if metadata is not UNSET:
            field_dict["metadata"] = metadata

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.create_node_payload_schema_metadata_type_0 import (
            CreateNodePayloadSchemaMetadataType0,  # noqa: PLC0415
        )

        d = dict(src_dict)
        node_type = NodeType(d.pop("node_type"))

        name = d.pop("name")

        def _parse_parent_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        parent_id = _parse_parent_id(d.pop("parent_id", UNSET))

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

        description = d.pop("description", UNSET)

        tags = cast(list[str], d.pop("tags", UNSET))

        def _parse_instructions(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        instructions = _parse_instructions(d.pop("instructions", UNSET))

        def _parse_summary(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        summary = _parse_summary(d.pop("summary", UNSET))

        def _parse_metadata(
            data: object,
        ) -> CreateNodePayloadSchemaMetadataType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                metadata_type_0 = CreateNodePayloadSchemaMetadataType0.from_dict(data)

                return metadata_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CreateNodePayloadSchemaMetadataType0 | None | Unset, data)

        metadata = _parse_metadata(d.pop("metadata", UNSET))

        create_node_payload_schema = cls(
            node_type=node_type,
            name=name,
            parent_id=parent_id,
            markdown=markdown,
            source_file_id=source_file_id,
            description=description,
            tags=tags,
            instructions=instructions,
            summary=summary,
            metadata=metadata,
        )

        create_node_payload_schema.additional_properties = d
        return create_node_payload_schema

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
