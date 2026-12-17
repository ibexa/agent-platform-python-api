from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="AgentUsingKnowledgeNodeResponseSchema")


@_attrs_define
class AgentUsingKnowledgeNodeResponseSchema:
    """Response schema for an agent that uses a given knowledge-base node.

    Attributes:
        id (int):
        identifier (str):
        name (str):
        description (None | str):
        is_enabled (bool):
        skill_attached (bool): True when the node is a skill attached to this agent; false when the agent only reaches
            the node through its knowledge-base scope.
    """

    id: int
    identifier: str
    name: str
    description: None | str
    is_enabled: bool
    skill_attached: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        identifier = self.identifier

        name = self.name

        description: None | str
        description = self.description

        is_enabled = self.is_enabled

        skill_attached = self.skill_attached

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "identifier": identifier,
                "name": name,
                "description": description,
                "is_enabled": is_enabled,
                "skill_attached": skill_attached,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        identifier = d.pop("identifier")

        name = d.pop("name")

        def _parse_description(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        description = _parse_description(d.pop("description"))

        is_enabled = d.pop("is_enabled")

        skill_attached = d.pop("skill_attached")

        agent_using_knowledge_node_response_schema = cls(
            id=id,
            identifier=identifier,
            name=name,
            description=description,
            is_enabled=is_enabled,
            skill_attached=skill_attached,
        )

        agent_using_knowledge_node_response_schema.additional_properties = d
        return agent_using_knowledge_node_response_schema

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
