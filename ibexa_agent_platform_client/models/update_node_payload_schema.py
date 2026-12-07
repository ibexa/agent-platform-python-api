from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.update_node_payload_schema_metadata_type_0 import (
        UpdateNodePayloadSchemaMetadataType0,
    )


T = TypeVar("T", bound="UpdateNodePayloadSchema")


@_attrs_define
class UpdateNodePayloadSchema:
    """Request schema for a node's own attributes (not the document body).

    PATCH semantics: an omitted field is left unchanged. A `null` summary or
    `metadata` clears it; `name` cannot be nulled (a node always has one) — omit
    it instead. At least one field must be present, so a payload that would change
    nothing is rejected rather than silently bumping the audit stamps.

    `None` therefore means two different things in this schema — the default for a
    field the client omitted, and an explicit "clear it" — and only
    `model_fields_set` separates them. `to_dto` is what resolves that ambiguity, so
    the two readings never escape this class.

        Attributes:
            name (None | str | Unset):
            summary (None | str | Unset): Free-text summary of the node. Omit to leave it unchanged, or pass null (or a
                blank string) to clear it.
            metadata (None | Unset | UpdateNodePayloadSchemaMetadataType0): Free-form JSON object of the caller's own keys
                and values — anything the organisation wants to record against the node (owner, department, retention class,
                external ids). Must be an object, not an array or a scalar; at most 64 top-level keys and 16384 bytes once
                serialized. An empty object is stored as no metadata. Replaces the stored object wholesale rather than merging
                into it: keys absent from the value you send are removed. Omit to leave it unchanged, or pass null to clear it.
    """

    name: None | str | Unset = UNSET
    summary: None | str | Unset = UNSET
    metadata: None | Unset | UpdateNodePayloadSchemaMetadataType0 = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.update_node_payload_schema_metadata_type_0 import (
            UpdateNodePayloadSchemaMetadataType0,  # noqa: PLC0415
        )

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        summary: None | str | Unset
        if isinstance(self.summary, Unset):
            summary = UNSET
        else:
            summary = self.summary

        metadata: dict[str, Any] | None | Unset
        if isinstance(self.metadata, Unset):
            metadata = UNSET
        elif isinstance(self.metadata, UpdateNodePayloadSchemaMetadataType0):
            metadata = self.metadata.to_dict()
        else:
            metadata = self.metadata

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if summary is not UNSET:
            field_dict["summary"] = summary
        if metadata is not UNSET:
            field_dict["metadata"] = metadata

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.update_node_payload_schema_metadata_type_0 import (
            UpdateNodePayloadSchemaMetadataType0,  # noqa: PLC0415
        )

        d = dict(src_dict)

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        def _parse_summary(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        summary = _parse_summary(d.pop("summary", UNSET))

        def _parse_metadata(
            data: object,
        ) -> None | Unset | UpdateNodePayloadSchemaMetadataType0:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                metadata_type_0 = UpdateNodePayloadSchemaMetadataType0.from_dict(data)

                return metadata_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UpdateNodePayloadSchemaMetadataType0, data)

        metadata = _parse_metadata(d.pop("metadata", UNSET))

        update_node_payload_schema = cls(
            name=name,
            summary=summary,
            metadata=metadata,
        )

        update_node_payload_schema.additional_properties = d
        return update_node_payload_schema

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
