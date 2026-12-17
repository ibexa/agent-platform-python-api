from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="ExecutionTraceMCPServerSchema")


@_attrs_define
class ExecutionTraceMCPServerSchema:
    """The MCP server that answered a tool step, as it was at the time.

    Attributes:
        id (int | None): MCP server ID. May no longer resolve
        name (None | str): The server's name at the time
        icon_url (None | str): The server's icon at the time: the one it reports about itself, else its catalog entry's.
            Null when it had neither, and for a step recorded before icons were kept
    """

    id: int | None
    name: None | str
    icon_url: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id: int | None
        id = self.id

        name: None | str
        name = self.name

        icon_url: None | str
        icon_url = self.icon_url

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "name": name,
                "icon_url": icon_url,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_id(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        id = _parse_id(d.pop("id"))

        def _parse_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        name = _parse_name(d.pop("name"))

        def _parse_icon_url(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        icon_url = _parse_icon_url(d.pop("icon_url"))

        execution_trace_mcp_server_schema = cls(
            id=id,
            name=name,
            icon_url=icon_url,
        )

        execution_trace_mcp_server_schema.additional_properties = d
        return execution_trace_mcp_server_schema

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
