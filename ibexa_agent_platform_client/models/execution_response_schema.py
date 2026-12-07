from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.execution_status import ExecutionStatus
from ..models.response_format import ResponseFormat
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.execution_language_model_schema import ExecutionLanguageModelSchema
    from ..models.execution_mcp_server_schema import ExecutionMCPServerSchema
    from ..models.execution_response_schema_args import ExecutionResponseSchemaArgs
    from ..models.execution_trigger_schema import ExecutionTriggerSchema
    from ..models.execution_usage_schema import ExecutionUsageSchema
    from ..models.execution_user_schema import ExecutionUserSchema


T = TypeVar("T", bound="ExecutionResponseSchema")


@_attrs_define
class ExecutionResponseSchema:
    """Pydantic schema for agent execution response.

    Attributes:
        id (int): Execution ID
        agent_id (int): Agent ID
        agent_name (str): Name of the agent that was run
        args (ExecutionResponseSchemaArgs): Optional args to pass to the agent during execution
        status (ExecutionStatus): Status values for an execution.
        duration (int | None): Execution duration in seconds
        created_by (ExecutionUserSchema | None): User who created the execution — the user the run is triggered on
            behalf of, for scheduled and webhook runs as well as manual ones
        updated_by (ExecutionUserSchema | None): User who last updated the execution
        conversation_id (int | None): Associated conversation ID
        result (Any | None): What the run produced, in the shape `response_format` names: an object for a run that
            answered in JSON, the agent's reply as text for one that answered in prose. Null until the run has produced
            something
        response_format (ResponseFormat): The shape an agent run is asked to answer in.

            `TEXT` is prose written for a person reading it; `JSON` is a structured
            object for a caller that parses it. Which one a run uses is decided when the
            execution is created and recorded on it, so the stored result can always be
            read back the way it was produced.

            Lives in `common` rather than next to either entity that carries it:
            `domain.execution` already imports `domain.trigger`, so putting this in
            either package would make the other's import cycle.
        started_at (datetime.datetime | None): Execution started time
        finished_at (datetime.datetime | None): Execution finished time
        created_at (datetime.datetime | None): Execution created time
        updated_at (datetime.datetime | None): Execution updated time
        trigger (ExecutionTriggerSchema | None | Unset): How the run was started
        usage (ExecutionUsageSchema | None | Unset): Token usage and cost, available once execution succeeds
        credits_ (None | str | Unset): Total credits consumed by this execution, or null if none were recorded.
        language_model (ExecutionLanguageModelSchema | None | Unset): The model the agent runs on
        mcp_servers (list[ExecutionMCPServerSchema] | Unset): Verified MCP servers attached to the agent. These are what
            the agent can reach, not necessarily what this run called. Served only by this endpoint, never by the executions
            list
        mcp_servers_count (int | Unset): Number of entries in `mcp_servers` Default: 0.
        tool_calls (int | Unset): How many tool calls the run made. Excludes the platform's own system tools
            (conversation context). 0 for a run that failed, whose conversation is discarded with it Default: 0.
        llm_calls (int | Unset): How many times the run reached a model. Counted the same way as `tool_calls` and with
            the same limits: a model call that requested nothing but system tools is not counted, and a failed run reports 0
            Default: 0.
        summary (None | str | Unset): A short outcome-focused recap of what this run did, written by a model after the
            run ends. Null while it is still being written — it is generated in the background once the run finishes, so it
            is never present the moment the run completes and appears on a later read. Also null for a run that produced no
            conversation, and for cancelled and failed runs, which are not summarised. Describes the run as it ended and is
            not revised if the conversation is continued afterwards. Served only by this endpoint, never by the executions
            list
    """

    id: int
    agent_id: int
    agent_name: str
    args: ExecutionResponseSchemaArgs
    status: ExecutionStatus
    duration: int | None
    created_by: ExecutionUserSchema | None
    updated_by: ExecutionUserSchema | None
    conversation_id: int | None
    result: Any | None
    response_format: ResponseFormat
    started_at: datetime.datetime | None
    finished_at: datetime.datetime | None
    created_at: datetime.datetime | None
    updated_at: datetime.datetime | None
    trigger: ExecutionTriggerSchema | None | Unset = UNSET
    usage: ExecutionUsageSchema | None | Unset = UNSET
    credits_: None | str | Unset = UNSET
    language_model: ExecutionLanguageModelSchema | None | Unset = UNSET
    mcp_servers: list[ExecutionMCPServerSchema] | Unset = UNSET
    mcp_servers_count: int | Unset = 0
    tool_calls: int | Unset = 0
    llm_calls: int | Unset = 0
    summary: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.execution_language_model_schema import (
            ExecutionLanguageModelSchema,  # noqa: PLC0415
        )
        from ..models.execution_trigger_schema import ExecutionTriggerSchema  # noqa: PLC0415
        from ..models.execution_usage_schema import ExecutionUsageSchema  # noqa: PLC0415
        from ..models.execution_user_schema import ExecutionUserSchema  # noqa: PLC0415

        id = self.id

        agent_id = self.agent_id

        agent_name = self.agent_name

        args = self.args.to_dict()

        status = self.status.value

        duration: int | None
        duration = self.duration

        created_by: dict[str, Any] | None
        if isinstance(self.created_by, ExecutionUserSchema):
            created_by = self.created_by.to_dict()
        else:
            created_by = self.created_by

        updated_by: dict[str, Any] | None
        if isinstance(self.updated_by, ExecutionUserSchema):
            updated_by = self.updated_by.to_dict()
        else:
            updated_by = self.updated_by

        conversation_id: int | None
        conversation_id = self.conversation_id

        result: Any | None
        result = self.result

        response_format = self.response_format.value

        started_at: None | str
        if isinstance(self.started_at, datetime.datetime):
            started_at = self.started_at.isoformat()
        else:
            started_at = self.started_at

        finished_at: None | str
        if isinstance(self.finished_at, datetime.datetime):
            finished_at = self.finished_at.isoformat()
        else:
            finished_at = self.finished_at

        created_at: None | str
        if isinstance(self.created_at, datetime.datetime):
            created_at = self.created_at.isoformat()
        else:
            created_at = self.created_at

        updated_at: None | str
        if isinstance(self.updated_at, datetime.datetime):
            updated_at = self.updated_at.isoformat()
        else:
            updated_at = self.updated_at

        trigger: dict[str, Any] | None | Unset
        if isinstance(self.trigger, Unset):
            trigger = UNSET
        elif isinstance(self.trigger, ExecutionTriggerSchema):
            trigger = self.trigger.to_dict()
        else:
            trigger = self.trigger

        usage: dict[str, Any] | None | Unset
        if isinstance(self.usage, Unset):
            usage = UNSET
        elif isinstance(self.usage, ExecutionUsageSchema):
            usage = self.usage.to_dict()
        else:
            usage = self.usage

        credits_: None | str | Unset
        if isinstance(self.credits_, Unset):
            credits_ = UNSET
        else:
            credits_ = self.credits_

        language_model: dict[str, Any] | None | Unset
        if isinstance(self.language_model, Unset):
            language_model = UNSET
        elif isinstance(self.language_model, ExecutionLanguageModelSchema):
            language_model = self.language_model.to_dict()
        else:
            language_model = self.language_model

        mcp_servers: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.mcp_servers, Unset):
            mcp_servers = []
            for mcp_servers_item_data in self.mcp_servers:
                mcp_servers_item = mcp_servers_item_data.to_dict()
                mcp_servers.append(mcp_servers_item)

        mcp_servers_count = self.mcp_servers_count

        tool_calls = self.tool_calls

        llm_calls = self.llm_calls

        summary: None | str | Unset
        if isinstance(self.summary, Unset):
            summary = UNSET
        else:
            summary = self.summary

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "agent_id": agent_id,
                "agent_name": agent_name,
                "args": args,
                "status": status,
                "duration": duration,
                "created_by": created_by,
                "updated_by": updated_by,
                "conversation_id": conversation_id,
                "result": result,
                "response_format": response_format,
                "started_at": started_at,
                "finished_at": finished_at,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )
        if trigger is not UNSET:
            field_dict["trigger"] = trigger
        if usage is not UNSET:
            field_dict["usage"] = usage
        if credits_ is not UNSET:
            field_dict["credits"] = credits_
        if language_model is not UNSET:
            field_dict["language_model"] = language_model
        if mcp_servers is not UNSET:
            field_dict["mcp_servers"] = mcp_servers
        if mcp_servers_count is not UNSET:
            field_dict["mcp_servers_count"] = mcp_servers_count
        if tool_calls is not UNSET:
            field_dict["tool_calls"] = tool_calls
        if llm_calls is not UNSET:
            field_dict["llm_calls"] = llm_calls
        if summary is not UNSET:
            field_dict["summary"] = summary

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.execution_language_model_schema import (
            ExecutionLanguageModelSchema,  # noqa: PLC0415
        )
        from ..models.execution_mcp_server_schema import ExecutionMCPServerSchema  # noqa: PLC0415
        from ..models.execution_response_schema_args import ExecutionResponseSchemaArgs  # noqa: PLC0415
        from ..models.execution_trigger_schema import ExecutionTriggerSchema  # noqa: PLC0415
        from ..models.execution_usage_schema import ExecutionUsageSchema  # noqa: PLC0415
        from ..models.execution_user_schema import ExecutionUserSchema  # noqa: PLC0415

        d = dict(src_dict)
        id = d.pop("id")

        agent_id = d.pop("agent_id")

        agent_name = d.pop("agent_name")

        args = ExecutionResponseSchemaArgs.from_dict(d.pop("args"))

        status = ExecutionStatus(d.pop("status"))

        def _parse_duration(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        duration = _parse_duration(d.pop("duration"))

        def _parse_created_by(data: object) -> ExecutionUserSchema | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                created_by_type_0 = ExecutionUserSchema.from_dict(data)

                return created_by_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ExecutionUserSchema | None, data)

        created_by = _parse_created_by(d.pop("created_by"))

        def _parse_updated_by(data: object) -> ExecutionUserSchema | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                updated_by_type_0 = ExecutionUserSchema.from_dict(data)

                return updated_by_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ExecutionUserSchema | None, data)

        updated_by = _parse_updated_by(d.pop("updated_by"))

        def _parse_conversation_id(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        conversation_id = _parse_conversation_id(d.pop("conversation_id"))

        def _parse_result(data: object) -> Any | None:
            if data is None:
                return data
            return cast(Any | None, data)

        result = _parse_result(d.pop("result"))

        response_format = ResponseFormat(d.pop("response_format"))

        def _parse_started_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                started_at_type_0 = datetime.datetime.fromisoformat(data)

                return started_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        started_at = _parse_started_at(d.pop("started_at"))

        def _parse_finished_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                finished_at_type_0 = datetime.datetime.fromisoformat(data)

                return finished_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        finished_at = _parse_finished_at(d.pop("finished_at"))

        def _parse_created_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                created_at_type_0 = datetime.datetime.fromisoformat(data)

                return created_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        created_at = _parse_created_at(d.pop("created_at"))

        def _parse_updated_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                updated_at_type_0 = datetime.datetime.fromisoformat(data)

                return updated_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        updated_at = _parse_updated_at(d.pop("updated_at"))

        def _parse_trigger(data: object) -> ExecutionTriggerSchema | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                trigger_type_0 = ExecutionTriggerSchema.from_dict(data)

                return trigger_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ExecutionTriggerSchema | None | Unset, data)

        trigger = _parse_trigger(d.pop("trigger", UNSET))

        def _parse_usage(data: object) -> ExecutionUsageSchema | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                usage_type_0 = ExecutionUsageSchema.from_dict(data)

                return usage_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ExecutionUsageSchema | None | Unset, data)

        usage = _parse_usage(d.pop("usage", UNSET))

        def _parse_credits_(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        credits_ = _parse_credits_(d.pop("credits", UNSET))

        def _parse_language_model(
            data: object,
        ) -> ExecutionLanguageModelSchema | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                language_model_type_0 = ExecutionLanguageModelSchema.from_dict(data)

                return language_model_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ExecutionLanguageModelSchema | None | Unset, data)

        language_model = _parse_language_model(d.pop("language_model", UNSET))

        _mcp_servers = d.pop("mcp_servers", UNSET)
        mcp_servers: list[ExecutionMCPServerSchema] | Unset = UNSET
        if _mcp_servers is not UNSET:
            mcp_servers = []
            for mcp_servers_item_data in _mcp_servers:
                mcp_servers_item = ExecutionMCPServerSchema.from_dict(
                    mcp_servers_item_data
                )

                mcp_servers.append(mcp_servers_item)

        mcp_servers_count = d.pop("mcp_servers_count", UNSET)

        tool_calls = d.pop("tool_calls", UNSET)

        llm_calls = d.pop("llm_calls", UNSET)

        def _parse_summary(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        summary = _parse_summary(d.pop("summary", UNSET))

        execution_response_schema = cls(
            id=id,
            agent_id=agent_id,
            agent_name=agent_name,
            args=args,
            status=status,
            duration=duration,
            created_by=created_by,
            updated_by=updated_by,
            conversation_id=conversation_id,
            result=result,
            response_format=response_format,
            started_at=started_at,
            finished_at=finished_at,
            created_at=created_at,
            updated_at=updated_at,
            trigger=trigger,
            usage=usage,
            credits_=credits_,
            language_model=language_model,
            mcp_servers=mcp_servers,
            mcp_servers_count=mcp_servers_count,
            tool_calls=tool_calls,
            llm_calls=llm_calls,
            summary=summary,
        )

        execution_response_schema.additional_properties = d
        return execution_response_schema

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
