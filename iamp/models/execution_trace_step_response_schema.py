from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.trace_step_status import TraceStepStatus
from ..models.trace_step_type import TraceStepType

if TYPE_CHECKING:
    from ..models.execution_trace_agent_schema import ExecutionTraceAgentSchema
    from ..models.execution_trace_error_schema import ExecutionTraceErrorSchema
    from ..models.execution_trace_mcp_server_schema import ExecutionTraceMCPServerSchema
    from ..models.execution_trace_tokens_schema import ExecutionTraceTokensSchema


T = TypeVar("T", bound="ExecutionTraceStepResponseSchema")


@_attrs_define
class ExecutionTraceStepResponseSchema:
    """One model call, tool attempt or summary of a run.

    Attributes:
        id (int): Step ID, which also orders the steps: a later step has a higher ID. For a run from before the trace,
            the ID of the message the step was rebuilt from
        parent_step_id (int | None): The step this step is nested under, such as the delegation that ran its sub-agent.
            Null at the top level
        attempt (int | None): Which attempt of the run the step belongs to, from 1. Null for a run from before the trace
        type_ (TraceStepType): What one step of a run was.
        status (TraceStepStatus): Where one step of a run stands.
        agent (ExecutionTraceAgentSchema): The agent that ran a step, as it was when the step started.
        model_identifier (None | str): `provider_type/model_id`, on model and summary steps
        tool_name (None | str): On tool steps
        tool_call_id (None | str): On tool steps
        mcp_server (ExecutionTraceMCPServerSchema | None): The MCP server that answered a tool step, if any
        input_ (Any | None): A tool step's arguments, or the tools a model step asked for. On an `input` step, `{args,
            user, trigger}`: the run's arguments; who started it, `{id, email, full_name}`, null when no user did; and how,
            `{id, definition_id, type, label}`, null when no trigger did. Copied when the attempt started. Over 64 KiB of
            JSON it is replaced by `{"truncated": true, "preview": "..."}`, the start of its JSON
        input_truncated (bool): Whether `input` was over 64 KiB and replaced by its start
        output (None | str): The tool's result or the model's text, cut at 64 KiB
        output_truncated (bool): Whether `output` was cut
        error (ExecutionTraceErrorSchema | None): Why the step failed. Null unless `status` is `failed`
        tokens (ExecutionTraceTokensSchema | None): On model and summary steps, when the provider reported them
        credits_ (None | str): What the step cost, priced as the credit ledger charges it, when the step closed: a model
            or summary call its tokens and one call, each attempt of an MCP tool one call, anything else nothing. A model
            call that failed costs 0. It includes the credits of the steps nested under it, so a delegation shows what its
            sub-agent cost: never add nested steps to it again. Null while the step runs, on the `input` step, and when it
            could not be priced, such as a step cut off before it closed
        started_at (datetime.datetime): When the call started
        finished_at (datetime.datetime | None): When the call ended. Null while it runs
        duration_ms (int | None): How long the call took. Null while it runs
        has_children (bool): Whether steps are nested under this one: a delegation's sub-agent steps, listed with
            `parent_step_id` set to this step's id
        child_execution_id (int | None): The run this step started in the background, on a `run_agent_in_background`
            delegation. That run has its own trace. Null on every other step
    """

    id: int
    parent_step_id: int | None
    attempt: int | None
    type_: TraceStepType
    status: TraceStepStatus
    agent: ExecutionTraceAgentSchema
    model_identifier: None | str
    tool_name: None | str
    tool_call_id: None | str
    mcp_server: ExecutionTraceMCPServerSchema | None
    input_: Any | None
    input_truncated: bool
    output: None | str
    output_truncated: bool
    error: ExecutionTraceErrorSchema | None
    tokens: ExecutionTraceTokensSchema | None
    credits_: None | str
    started_at: datetime.datetime
    finished_at: datetime.datetime | None
    duration_ms: int | None
    has_children: bool
    child_execution_id: int | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.execution_trace_error_schema import ExecutionTraceErrorSchema  # noqa: PLC0415
        from ..models.execution_trace_mcp_server_schema import (
            ExecutionTraceMCPServerSchema,  # noqa: PLC0415
        )
        from ..models.execution_trace_tokens_schema import ExecutionTraceTokensSchema  # noqa: PLC0415

        id = self.id

        parent_step_id: int | None
        parent_step_id = self.parent_step_id

        attempt: int | None
        attempt = self.attempt

        type_ = self.type_.value

        status = self.status.value

        agent = self.agent.to_dict()

        model_identifier: None | str
        model_identifier = self.model_identifier

        tool_name: None | str
        tool_name = self.tool_name

        tool_call_id: None | str
        tool_call_id = self.tool_call_id

        mcp_server: dict[str, Any] | None
        if isinstance(self.mcp_server, ExecutionTraceMCPServerSchema):
            mcp_server = self.mcp_server.to_dict()
        else:
            mcp_server = self.mcp_server

        input_: Any | None
        input_ = self.input_

        input_truncated = self.input_truncated

        output: None | str
        output = self.output

        output_truncated = self.output_truncated

        error: dict[str, Any] | None
        if isinstance(self.error, ExecutionTraceErrorSchema):
            error = self.error.to_dict()
        else:
            error = self.error

        tokens: dict[str, Any] | None
        if isinstance(self.tokens, ExecutionTraceTokensSchema):
            tokens = self.tokens.to_dict()
        else:
            tokens = self.tokens

        credits_: None | str
        credits_ = self.credits_

        started_at = self.started_at.isoformat()

        finished_at: None | str
        if isinstance(self.finished_at, datetime.datetime):
            finished_at = self.finished_at.isoformat()
        else:
            finished_at = self.finished_at

        duration_ms: int | None
        duration_ms = self.duration_ms

        has_children = self.has_children

        child_execution_id: int | None
        child_execution_id = self.child_execution_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "parent_step_id": parent_step_id,
                "attempt": attempt,
                "type": type_,
                "status": status,
                "agent": agent,
                "model_identifier": model_identifier,
                "tool_name": tool_name,
                "tool_call_id": tool_call_id,
                "mcp_server": mcp_server,
                "input": input_,
                "input_truncated": input_truncated,
                "output": output,
                "output_truncated": output_truncated,
                "error": error,
                "tokens": tokens,
                "credits": credits_,
                "started_at": started_at,
                "finished_at": finished_at,
                "duration_ms": duration_ms,
                "has_children": has_children,
                "child_execution_id": child_execution_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.execution_trace_agent_schema import ExecutionTraceAgentSchema  # noqa: PLC0415
        from ..models.execution_trace_error_schema import ExecutionTraceErrorSchema  # noqa: PLC0415
        from ..models.execution_trace_mcp_server_schema import (
            ExecutionTraceMCPServerSchema,  # noqa: PLC0415
        )
        from ..models.execution_trace_tokens_schema import ExecutionTraceTokensSchema  # noqa: PLC0415

        d = dict(src_dict)
        id = d.pop("id")

        def _parse_parent_step_id(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        parent_step_id = _parse_parent_step_id(d.pop("parent_step_id"))

        def _parse_attempt(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        attempt = _parse_attempt(d.pop("attempt"))

        type_ = TraceStepType(d.pop("type"))

        status = TraceStepStatus(d.pop("status"))

        agent = ExecutionTraceAgentSchema.from_dict(d.pop("agent"))

        def _parse_model_identifier(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        model_identifier = _parse_model_identifier(d.pop("model_identifier"))

        def _parse_tool_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        tool_name = _parse_tool_name(d.pop("tool_name"))

        def _parse_tool_call_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        tool_call_id = _parse_tool_call_id(d.pop("tool_call_id"))

        def _parse_mcp_server(data: object) -> ExecutionTraceMCPServerSchema | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                mcp_server_type_0 = ExecutionTraceMCPServerSchema.from_dict(data)

                return mcp_server_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ExecutionTraceMCPServerSchema | None, data)

        mcp_server = _parse_mcp_server(d.pop("mcp_server"))

        def _parse_input_(data: object) -> Any | None:
            if data is None:
                return data
            return cast(Any | None, data)

        input_ = _parse_input_(d.pop("input"))

        input_truncated = d.pop("input_truncated")

        def _parse_output(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        output = _parse_output(d.pop("output"))

        output_truncated = d.pop("output_truncated")

        def _parse_error(data: object) -> ExecutionTraceErrorSchema | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                error_type_0 = ExecutionTraceErrorSchema.from_dict(data)

                return error_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ExecutionTraceErrorSchema | None, data)

        error = _parse_error(d.pop("error"))

        def _parse_tokens(data: object) -> ExecutionTraceTokensSchema | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                tokens_type_0 = ExecutionTraceTokensSchema.from_dict(data)

                return tokens_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ExecutionTraceTokensSchema | None, data)

        tokens = _parse_tokens(d.pop("tokens"))

        def _parse_credits_(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        credits_ = _parse_credits_(d.pop("credits"))

        started_at = datetime.datetime.fromisoformat(d.pop("started_at"))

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

        def _parse_duration_ms(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        duration_ms = _parse_duration_ms(d.pop("duration_ms"))

        has_children = d.pop("has_children")

        def _parse_child_execution_id(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        child_execution_id = _parse_child_execution_id(d.pop("child_execution_id"))

        execution_trace_step_response_schema = cls(
            id=id,
            parent_step_id=parent_step_id,
            attempt=attempt,
            type_=type_,
            status=status,
            agent=agent,
            model_identifier=model_identifier,
            tool_name=tool_name,
            tool_call_id=tool_call_id,
            mcp_server=mcp_server,
            input_=input_,
            input_truncated=input_truncated,
            output=output,
            output_truncated=output_truncated,
            error=error,
            tokens=tokens,
            credits_=credits_,
            started_at=started_at,
            finished_at=finished_at,
            duration_ms=duration_ms,
            has_children=has_children,
            child_execution_id=child_execution_id,
        )

        execution_trace_step_response_schema.additional_properties = d
        return execution_trace_step_response_schema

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
