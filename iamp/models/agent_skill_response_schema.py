from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="AgentSkillResponseSchema")


@_attrs_define
class AgentSkillResponseSchema:
    """A knowledge-base skill attached to an agent.

    Attributes:
        node_id (int):
        name (str): The name the agent activates the skill by.
        description (str): The published version's description: what the agent reads to decide when to use the skill.
        published_version_id (int): The version the agent is served at run time.
    """

    node_id: int
    name: str
    description: str
    published_version_id: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        node_id = self.node_id

        name = self.name

        description = self.description

        published_version_id = self.published_version_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "node_id": node_id,
                "name": name,
                "description": description,
                "published_version_id": published_version_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        node_id = d.pop("node_id")

        name = d.pop("name")

        description = d.pop("description")

        published_version_id = d.pop("published_version_id")

        agent_skill_response_schema = cls(
            node_id=node_id,
            name=name,
            description=description,
            published_version_id=published_version_id,
        )

        agent_skill_response_schema.additional_properties = d
        return agent_skill_response_schema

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
