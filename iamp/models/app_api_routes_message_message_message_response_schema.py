from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.tool_call_status import ToolCallStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.message_mcp_server_schema import MessageMCPServerSchema


T = TypeVar("T", bound="AppApiRoutesMessageMessageMessageResponseSchema")


@_attrs_define
class AppApiRoutesMessageMessageMessageResponseSchema:
    """Pydantic schema for message response.

    Attributes:
        id (int):
        conversation_id (int):
        role (str):
        content (str):
        action (None | str):
        tool_name (None | str):
        mcp_server (MessageMCPServerSchema | None): The MCP server that answered, on a tool result. Null on every other
            message, for a tool no MCP server serves, such as a sub-agent, and for calls recorded before the server was
        created_at (datetime.datetime):
        tool_status (None | ToolCallStatus | Unset): How a tool call ended. Null on every message that is not a tool
            result, and on tool results from runs that predate the outcome being recorded — null never means the call
            succeeded
    """

    id: int
    conversation_id: int
    role: str
    content: str
    action: None | str
    tool_name: None | str
    mcp_server: MessageMCPServerSchema | None
    created_at: datetime.datetime
    tool_status: None | ToolCallStatus | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.message_mcp_server_schema import MessageMCPServerSchema  # noqa: PLC0415

        id = self.id

        conversation_id = self.conversation_id

        role = self.role

        content = self.content

        action: None | str
        action = self.action

        tool_name: None | str
        tool_name = self.tool_name

        mcp_server: dict[str, Any] | None
        if isinstance(self.mcp_server, MessageMCPServerSchema):
            mcp_server = self.mcp_server.to_dict()
        else:
            mcp_server = self.mcp_server

        created_at = self.created_at.isoformat()

        tool_status: None | str | Unset
        if isinstance(self.tool_status, Unset):
            tool_status = UNSET
        elif isinstance(self.tool_status, ToolCallStatus):
            tool_status = self.tool_status.value
        else:
            tool_status = self.tool_status

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "conversation_id": conversation_id,
                "role": role,
                "content": content,
                "action": action,
                "tool_name": tool_name,
                "mcp_server": mcp_server,
                "created_at": created_at,
            }
        )
        if tool_status is not UNSET:
            field_dict["tool_status"] = tool_status

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.message_mcp_server_schema import MessageMCPServerSchema  # noqa: PLC0415

        d = dict(src_dict)
        id = d.pop("id")

        conversation_id = d.pop("conversation_id")

        role = d.pop("role")

        content = d.pop("content")

        def _parse_action(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        action = _parse_action(d.pop("action"))

        def _parse_tool_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        tool_name = _parse_tool_name(d.pop("tool_name"))

        def _parse_mcp_server(data: object) -> MessageMCPServerSchema | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                mcp_server_type_0 = MessageMCPServerSchema.from_dict(data)

                return mcp_server_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(MessageMCPServerSchema | None, data)

        mcp_server = _parse_mcp_server(d.pop("mcp_server"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        def _parse_tool_status(data: object) -> None | ToolCallStatus | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                tool_status_type_0 = ToolCallStatus(data)

                return tool_status_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ToolCallStatus | Unset, data)

        tool_status = _parse_tool_status(d.pop("tool_status", UNSET))

        app_api_routes_message_message_message_response_schema = cls(
            id=id,
            conversation_id=conversation_id,
            role=role,
            content=content,
            action=action,
            tool_name=tool_name,
            mcp_server=mcp_server,
            created_at=created_at,
            tool_status=tool_status,
        )

        app_api_routes_message_message_message_response_schema.additional_properties = d
        return app_api_routes_message_message_message_response_schema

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
