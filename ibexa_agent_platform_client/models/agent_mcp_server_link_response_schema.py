from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="AgentMCPServerLinkResponseSchema")


@_attrs_define
class AgentMCPServerLinkResponseSchema:
    """Pydantic schema for agent-MCP server link response.

    Attributes:
        mcp_server_id (int):
        enabled_tools (list[str]):
    """

    mcp_server_id: int
    enabled_tools: list[str]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        mcp_server_id = self.mcp_server_id

        enabled_tools = self.enabled_tools

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "mcp_server_id": mcp_server_id,
                "enabled_tools": enabled_tools,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        mcp_server_id = d.pop("mcp_server_id")

        enabled_tools = cast(list[str], d.pop("enabled_tools"))

        agent_mcp_server_link_response_schema = cls(
            mcp_server_id=mcp_server_id,
            enabled_tools=enabled_tools,
        )

        agent_mcp_server_link_response_schema.additional_properties = d
        return agent_mcp_server_link_response_schema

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
