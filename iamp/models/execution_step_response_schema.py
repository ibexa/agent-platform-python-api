from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.execution_step_status import ExecutionStepStatus

if TYPE_CHECKING:
    from ..models.execution_step_response_schema_tool_args_type_0 import (
        ExecutionStepResponseSchemaToolArgsType0,
    )


T = TypeVar("T", bound="ExecutionStepResponseSchema")


@_attrs_define
class ExecutionStepResponseSchema:
    """One thing the agent did during a run.

    Attributes:
        id (int): Step ID
        order (int): Position within the run; also the pagination cursor
        title (str): What ran, derived from the tool that was called. Available as soon as the run ends
        description (None | str): A short account of what happened, written by a background job after the run. Null
            until that job completes, and permanently null if it could not run — render the step from `title` and treat this
            as an extra
        status (ExecutionStepStatus): How one step of a run turned out.

            `UNKNOWN` is a real answer, not a placeholder. Steps recorded before tool
            outcomes were persisted cannot be classified, and a step shown as completed
            when nobody knows whether it was is worse than one shown as unknown.
        tool_name (None | str): Tool that was called. Null for the agent's closing reply
        tool_args (ExecutionStepResponseSchemaToolArgsType0 | None): Arguments the agent passed to the tool
        tool_result (None | str): What the tool returned. Failures are kept in full; successful results are truncated
        mcp_server_id (int | None): MCP server that served the call, as it was identified at the time. Null for an
            agent's own response and for tools not backed by an MCP server. Not guaranteed to still resolve: this is a
            record of what ran, so it keeps naming a server that has since been deleted — read `mcp_server_name` for display
            and treat a lookup failure as expected
        mcp_server_name (None | str): Name of the MCP server as it was at the time of the call, stored alongside the id
            so the record survives that server being renamed or deleted
        mcp_server_icon_url (None | str): Icon URL of the MCP server as it was at the time of the call, kept alongside
            its name. Null when the server had no icon, and for calls recorded before icons were kept
        created_at (datetime.datetime): When the step was recorded
    """

    id: int
    order: int
    title: str
    description: None | str
    status: ExecutionStepStatus
    tool_name: None | str
    tool_args: ExecutionStepResponseSchemaToolArgsType0 | None
    tool_result: None | str
    mcp_server_id: int | None
    mcp_server_name: None | str
    mcp_server_icon_url: None | str
    created_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.execution_step_response_schema_tool_args_type_0 import (
            ExecutionStepResponseSchemaToolArgsType0,  # noqa: PLC0415
        )

        id = self.id

        order = self.order

        title = self.title

        description: None | str
        description = self.description

        status = self.status.value

        tool_name: None | str
        tool_name = self.tool_name

        tool_args: dict[str, Any] | None
        if isinstance(self.tool_args, ExecutionStepResponseSchemaToolArgsType0):
            tool_args = self.tool_args.to_dict()
        else:
            tool_args = self.tool_args

        tool_result: None | str
        tool_result = self.tool_result

        mcp_server_id: int | None
        mcp_server_id = self.mcp_server_id

        mcp_server_name: None | str
        mcp_server_name = self.mcp_server_name

        mcp_server_icon_url: None | str
        mcp_server_icon_url = self.mcp_server_icon_url

        created_at = self.created_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "order": order,
                "title": title,
                "description": description,
                "status": status,
                "tool_name": tool_name,
                "tool_args": tool_args,
                "tool_result": tool_result,
                "mcp_server_id": mcp_server_id,
                "mcp_server_name": mcp_server_name,
                "mcp_server_icon_url": mcp_server_icon_url,
                "created_at": created_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.execution_step_response_schema_tool_args_type_0 import (
            ExecutionStepResponseSchemaToolArgsType0,  # noqa: PLC0415
        )

        d = dict(src_dict)
        id = d.pop("id")

        order = d.pop("order")

        title = d.pop("title")

        def _parse_description(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        description = _parse_description(d.pop("description"))

        status = ExecutionStepStatus(d.pop("status"))

        def _parse_tool_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        tool_name = _parse_tool_name(d.pop("tool_name"))

        def _parse_tool_args(
            data: object,
        ) -> ExecutionStepResponseSchemaToolArgsType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                tool_args_type_0 = ExecutionStepResponseSchemaToolArgsType0.from_dict(
                    data
                )

                return tool_args_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ExecutionStepResponseSchemaToolArgsType0 | None, data)

        tool_args = _parse_tool_args(d.pop("tool_args"))

        def _parse_tool_result(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        tool_result = _parse_tool_result(d.pop("tool_result"))

        def _parse_mcp_server_id(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        mcp_server_id = _parse_mcp_server_id(d.pop("mcp_server_id"))

        def _parse_mcp_server_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        mcp_server_name = _parse_mcp_server_name(d.pop("mcp_server_name"))

        def _parse_mcp_server_icon_url(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        mcp_server_icon_url = _parse_mcp_server_icon_url(d.pop("mcp_server_icon_url"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        execution_step_response_schema = cls(
            id=id,
            order=order,
            title=title,
            description=description,
            status=status,
            tool_name=tool_name,
            tool_args=tool_args,
            tool_result=tool_result,
            mcp_server_id=mcp_server_id,
            mcp_server_name=mcp_server_name,
            mcp_server_icon_url=mcp_server_icon_url,
            created_at=created_at,
        )

        execution_step_response_schema.additional_properties = d
        return execution_step_response_schema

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
