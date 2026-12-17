from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="ExecutionMCPServerSchema")


@_attrs_define
class ExecutionMCPServerSchema:
    """An MCP server the execution's agent can reach.

    Attributes:
        id (int | None): MCP server ID
        name (str): MCP server name
        identifier (str): MCP server identifier
        description (None | str): What the server provides, from its catalog entry. Null for a server added by hand
            rather than installed from the catalog
        icon_url (None | str): Icon URL: the one the server reports about itself, else its catalog entry's. Null when it
            has neither
    """

    id: int | None
    name: str
    identifier: str
    description: None | str
    icon_url: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id: int | None
        id = self.id

        name = self.name

        identifier = self.identifier

        description: None | str
        description = self.description

        icon_url: None | str
        icon_url = self.icon_url

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "name": name,
                "identifier": identifier,
                "description": description,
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

        name = d.pop("name")

        identifier = d.pop("identifier")

        def _parse_description(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        description = _parse_description(d.pop("description"))

        def _parse_icon_url(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        icon_url = _parse_icon_url(d.pop("icon_url"))

        execution_mcp_server_schema = cls(
            id=id,
            name=name,
            identifier=identifier,
            description=description,
            icon_url=icon_url,
        )

        execution_mcp_server_schema.additional_properties = d
        return execution_mcp_server_schema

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
