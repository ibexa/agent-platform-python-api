from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.agent_mcp_server_link_response_schema import (
        AgentMCPServerLinkResponseSchema,
    )


T = TypeVar("T", bound="AgentMCPServerLinksResponseSchema")


@_attrs_define
class AgentMCPServerLinksResponseSchema:
    """Pydantic schema for list of agent-MCP server links.

    Attributes:
        mcp_server_links (list[AgentMCPServerLinkResponseSchema]):
    """

    mcp_server_links: list[AgentMCPServerLinkResponseSchema]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        mcp_server_links = []
        for mcp_server_links_item_data in self.mcp_server_links:
            mcp_server_links_item = mcp_server_links_item_data.to_dict()
            mcp_server_links.append(mcp_server_links_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "mcp_server_links": mcp_server_links,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.agent_mcp_server_link_response_schema import (
            AgentMCPServerLinkResponseSchema,  # noqa: PLC0415
        )

        d = dict(src_dict)
        mcp_server_links = []
        _mcp_server_links = d.pop("mcp_server_links")
        for mcp_server_links_item_data in _mcp_server_links:
            mcp_server_links_item = AgentMCPServerLinkResponseSchema.from_dict(
                mcp_server_links_item_data
            )

            mcp_server_links.append(mcp_server_links_item)

        agent_mcp_server_links_response_schema = cls(
            mcp_server_links=mcp_server_links,
        )

        agent_mcp_server_links_response_schema.additional_properties = d
        return agent_mcp_server_links_response_schema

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
