from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="SubAgentLinkResponseSchema")


@_attrs_define
class SubAgentLinkResponseSchema:
    """Schema for sub-agent link response.

    Attributes:
        sub_agent_id (int):
        name (str):
        identifier (str):
    """

    sub_agent_id: int
    name: str
    identifier: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        sub_agent_id = self.sub_agent_id

        name = self.name

        identifier = self.identifier

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "sub_agent_id": sub_agent_id,
                "name": name,
                "identifier": identifier,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        sub_agent_id = d.pop("sub_agent_id")

        name = d.pop("name")

        identifier = d.pop("identifier")

        sub_agent_link_response_schema = cls(
            sub_agent_id=sub_agent_id,
            name=name,
            identifier=identifier,
        )

        sub_agent_link_response_schema.additional_properties = d
        return sub_agent_link_response_schema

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
