from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="UpdateSkillDraftPayloadSchema")


@_attrs_define
class UpdateSkillDraftPayloadSchema:
    """Request schema for replacing a skill's draft content.

    PUT semantics: every field is replaced, and an omitted field is cleared.

        Attributes:
            description (str | Unset): What the skill does and when to use it: the only text an agent reads before deciding
                to activate the skill. Required to publish. Default: ''.
            tags (list[str] | Unset): Labels for finding the skill; trimmed, lowercased and de-duplicated, then at most 20.
                Each is letters, digits and single hyphens.
            instructions (str | Unset): The Markdown instructions an agent follows once it activates the skill. Required to
                publish. Link a file attached to the skill as `attachment:<id>`, e.g. `[Template](attachment:<id>)`; an agent
                reads the attachments the published instructions link. Default: ''.
    """

    description: str | Unset = ""
    tags: list[str] | Unset = UNSET
    instructions: str | Unset = ""
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        description = self.description

        tags: list[str] | Unset = UNSET
        if not isinstance(self.tags, Unset):
            tags = self.tags

        instructions = self.instructions

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if description is not UNSET:
            field_dict["description"] = description
        if tags is not UNSET:
            field_dict["tags"] = tags
        if instructions is not UNSET:
            field_dict["instructions"] = instructions

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        description = d.pop("description", UNSET)

        tags = cast(list[str], d.pop("tags", UNSET))

        instructions = d.pop("instructions", UNSET)

        update_skill_draft_payload_schema = cls(
            description=description,
            tags=tags,
            instructions=instructions,
        )

        update_skill_draft_payload_schema.additional_properties = d
        return update_skill_draft_payload_schema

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
