from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.execution_status import ExecutionStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.execution_error_schema import ExecutionErrorSchema
    from ..models.execution_list_item_response_schema_args import (
        ExecutionListItemResponseSchemaArgs,
    )
    from ..models.execution_trigger_summary_schema import ExecutionTriggerSummarySchema
    from ..models.execution_user_schema import ExecutionUserSchema


T = TypeVar("T", bound="ExecutionListItemResponseSchema")


@_attrs_define
class ExecutionListItemResponseSchema:
    """Pydantic schema for agent execution list item response.

    Attributes:
        id (int): Execution ID
        agent_id (int): Agent ID
        agent_name (str): Name of the agent that was run
        args (ExecutionListItemResponseSchemaArgs): Optional args to pass to the agent during execution
        status (ExecutionStatus): Status values for an execution.
        duration (int | None): Execution duration in seconds
        created_by (ExecutionUserSchema | None): User who created the execution — the user the run is triggered on
            behalf of, for scheduled and webhook runs as well as manual ones
        updated_by (ExecutionUserSchema | None): User who last updated the execution
        started_at (datetime.datetime | None): Execution started time
        finished_at (datetime.datetime | None): Execution finished time
        created_at (datetime.datetime | None): Execution created time
        updated_at (datetime.datetime | None): Execution updated time
        trigger (ExecutionTriggerSummarySchema | None | Unset): How the run was started. Without the trigger's own
            settings, which a single execution carries and a list does not
        credits_ (None | str | Unset): Total credits consumed by this execution, or null if none were recorded.
        error (ExecutionErrorSchema | None | Unset): Why the run failed. Null unless `status` is FAILURE, and null for
            runs that failed before failures were recorded
    """

    id: int
    agent_id: int
    agent_name: str
    args: ExecutionListItemResponseSchemaArgs
    status: ExecutionStatus
    duration: int | None
    created_by: ExecutionUserSchema | None
    updated_by: ExecutionUserSchema | None
    started_at: datetime.datetime | None
    finished_at: datetime.datetime | None
    created_at: datetime.datetime | None
    updated_at: datetime.datetime | None
    trigger: ExecutionTriggerSummarySchema | None | Unset = UNSET
    credits_: None | str | Unset = UNSET
    error: ExecutionErrorSchema | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.execution_error_schema import ExecutionErrorSchema  # noqa: PLC0415
        from ..models.execution_trigger_summary_schema import (
            ExecutionTriggerSummarySchema,  # noqa: PLC0415
        )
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
        elif isinstance(self.trigger, ExecutionTriggerSummarySchema):
            trigger = self.trigger.to_dict()
        else:
            trigger = self.trigger

        credits_: None | str | Unset
        if isinstance(self.credits_, Unset):
            credits_ = UNSET
        else:
            credits_ = self.credits_

        error: dict[str, Any] | None | Unset
        if isinstance(self.error, Unset):
            error = UNSET
        elif isinstance(self.error, ExecutionErrorSchema):
            error = self.error.to_dict()
        else:
            error = self.error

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
                "started_at": started_at,
                "finished_at": finished_at,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )
        if trigger is not UNSET:
            field_dict["trigger"] = trigger
        if credits_ is not UNSET:
            field_dict["credits"] = credits_
        if error is not UNSET:
            field_dict["error"] = error

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.execution_error_schema import ExecutionErrorSchema  # noqa: PLC0415
        from ..models.execution_list_item_response_schema_args import (
            ExecutionListItemResponseSchemaArgs,  # noqa: PLC0415
        )
        from ..models.execution_trigger_summary_schema import (
            ExecutionTriggerSummarySchema,  # noqa: PLC0415
        )
        from ..models.execution_user_schema import ExecutionUserSchema  # noqa: PLC0415

        d = dict(src_dict)
        id = d.pop("id")

        agent_id = d.pop("agent_id")

        agent_name = d.pop("agent_name")

        args = ExecutionListItemResponseSchemaArgs.from_dict(d.pop("args"))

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

        def _parse_trigger(
            data: object,
        ) -> ExecutionTriggerSummarySchema | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                trigger_type_0 = ExecutionTriggerSummarySchema.from_dict(data)

                return trigger_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ExecutionTriggerSummarySchema | None | Unset, data)

        trigger = _parse_trigger(d.pop("trigger", UNSET))

        def _parse_credits_(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        credits_ = _parse_credits_(d.pop("credits", UNSET))

        def _parse_error(data: object) -> ExecutionErrorSchema | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                error_type_0 = ExecutionErrorSchema.from_dict(data)

                return error_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ExecutionErrorSchema | None | Unset, data)

        error = _parse_error(d.pop("error", UNSET))

        execution_list_item_response_schema = cls(
            id=id,
            agent_id=agent_id,
            agent_name=agent_name,
            args=args,
            status=status,
            duration=duration,
            created_by=created_by,
            updated_by=updated_by,
            started_at=started_at,
            finished_at=finished_at,
            created_at=created_at,
            updated_at=updated_at,
            trigger=trigger,
            credits_=credits_,
            error=error,
        )

        execution_list_item_response_schema.additional_properties = d
        return execution_list_item_response_schema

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
