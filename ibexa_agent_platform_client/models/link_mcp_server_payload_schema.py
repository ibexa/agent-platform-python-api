from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="LinkMCPServerPayloadSchema")


@_attrs_define
class LinkMCPServerPayloadSchema:
    """Pydantic schema for linking an MCP server to an agent.

    Attributes:
        enabled_tools (list[str] | Unset): List of tool names to enable for this agent-server link
    """

    enabled_tools: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        enabled_tools: list[str] | Unset = UNSET
        if not isinstance(self.enabled_tools, Unset):
            enabled_tools = self.enabled_tools

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if enabled_tools is not UNSET:
            field_dict["enabled_tools"] = enabled_tools

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        enabled_tools = cast(list[str], d.pop("enabled_tools", UNSET))

        link_mcp_server_payload_schema = cls(
            enabled_tools=enabled_tools,
        )

        link_mcp_server_payload_schema.additional_properties = d
        return link_mcp_server_payload_schema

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
