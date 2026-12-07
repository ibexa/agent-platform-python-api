from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.last_execution_schema import LastExecutionSchema
    from ..models.next_scheduled_execution_schema import NextScheduledExecutionSchema
    from ..models.running_executions_schema import RunningExecutionsSchema
    from ..models.top_trigger_schema import TopTriggerSchema
    from ..models.trigger_type_execution_count_schema import (
        TriggerTypeExecutionCountSchema,
    )


T = TypeVar("T", bound="AgentExecutionsOverviewResponseSchema")


@_attrs_define
class AgentExecutionsOverviewResponseSchema:
    """Response for the "Executions" tab on the Agent Details page.

    Attributes:
        running (RunningExecutionsSchema): Currently-running executions for an agent.
        next_scheduled (NextScheduledExecutionSchema | None): The agent's next scheduled execution, or null if it has no
            active schedule trigger.
        last_finished (LastExecutionSchema | None): The agent's most recent successful execution, or null if it has
            none.
        last_failed (LastExecutionSchema | None): The agent's most recent failed execution, or null if it has none.
        top_triggers (list[TopTriggerSchema]): The agent's top triggers by all-time execution count, descending.
        by_trigger_type (list[TriggerTypeExecutionCountSchema]): All-time execution counts bucketed by coarse trigger
            type. Always carries every TriggerType member, zero-filled where there was no matching execution.
        scheduled_this_month (int): Executions started by a scheduler trigger since the start of the current calendar
            month, up to now. A historical count, not a forward projection of remaining cron fires this month.
    """

    running: RunningExecutionsSchema
    next_scheduled: NextScheduledExecutionSchema | None
    last_finished: LastExecutionSchema | None
    last_failed: LastExecutionSchema | None
    top_triggers: list[TopTriggerSchema]
    by_trigger_type: list[TriggerTypeExecutionCountSchema]
    scheduled_this_month: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.last_execution_schema import LastExecutionSchema  # noqa: PLC0415
        from ..models.next_scheduled_execution_schema import (
            NextScheduledExecutionSchema,  # noqa: PLC0415
        )

        running = self.running.to_dict()

        next_scheduled: dict[str, Any] | None
        if isinstance(self.next_scheduled, NextScheduledExecutionSchema):
            next_scheduled = self.next_scheduled.to_dict()
        else:
            next_scheduled = self.next_scheduled

        last_finished: dict[str, Any] | None
        if isinstance(self.last_finished, LastExecutionSchema):
            last_finished = self.last_finished.to_dict()
        else:
            last_finished = self.last_finished

        last_failed: dict[str, Any] | None
        if isinstance(self.last_failed, LastExecutionSchema):
            last_failed = self.last_failed.to_dict()
        else:
            last_failed = self.last_failed

        top_triggers = []
        for top_triggers_item_data in self.top_triggers:
            top_triggers_item = top_triggers_item_data.to_dict()
            top_triggers.append(top_triggers_item)

        by_trigger_type = []
        for by_trigger_type_item_data in self.by_trigger_type:
            by_trigger_type_item = by_trigger_type_item_data.to_dict()
            by_trigger_type.append(by_trigger_type_item)

        scheduled_this_month = self.scheduled_this_month

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "running": running,
                "next_scheduled": next_scheduled,
                "last_finished": last_finished,
                "last_failed": last_failed,
                "top_triggers": top_triggers,
                "by_trigger_type": by_trigger_type,
                "scheduled_this_month": scheduled_this_month,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.last_execution_schema import LastExecutionSchema  # noqa: PLC0415
        from ..models.next_scheduled_execution_schema import (
            NextScheduledExecutionSchema,  # noqa: PLC0415
        )
        from ..models.running_executions_schema import RunningExecutionsSchema  # noqa: PLC0415
        from ..models.top_trigger_schema import TopTriggerSchema  # noqa: PLC0415
        from ..models.trigger_type_execution_count_schema import (
            TriggerTypeExecutionCountSchema,  # noqa: PLC0415
        )

        d = dict(src_dict)
        running = RunningExecutionsSchema.from_dict(d.pop("running"))

        def _parse_next_scheduled(data: object) -> NextScheduledExecutionSchema | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                next_scheduled_type_0 = NextScheduledExecutionSchema.from_dict(data)

                return next_scheduled_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(NextScheduledExecutionSchema | None, data)

        next_scheduled = _parse_next_scheduled(d.pop("next_scheduled"))

        def _parse_last_finished(data: object) -> LastExecutionSchema | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                last_finished_type_0 = LastExecutionSchema.from_dict(data)

                return last_finished_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(LastExecutionSchema | None, data)

        last_finished = _parse_last_finished(d.pop("last_finished"))

        def _parse_last_failed(data: object) -> LastExecutionSchema | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                last_failed_type_0 = LastExecutionSchema.from_dict(data)

                return last_failed_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(LastExecutionSchema | None, data)

        last_failed = _parse_last_failed(d.pop("last_failed"))

        top_triggers = []
        _top_triggers = d.pop("top_triggers")
        for top_triggers_item_data in _top_triggers:
            top_triggers_item = TopTriggerSchema.from_dict(top_triggers_item_data)

            top_triggers.append(top_triggers_item)

        by_trigger_type = []
        _by_trigger_type = d.pop("by_trigger_type")
        for by_trigger_type_item_data in _by_trigger_type:
            by_trigger_type_item = TriggerTypeExecutionCountSchema.from_dict(
                by_trigger_type_item_data
            )

            by_trigger_type.append(by_trigger_type_item)

        scheduled_this_month = d.pop("scheduled_this_month")

        agent_executions_overview_response_schema = cls(
            running=running,
            next_scheduled=next_scheduled,
            last_finished=last_finished,
            last_failed=last_failed,
            top_triggers=top_triggers,
            by_trigger_type=by_trigger_type,
            scheduled_this_month=scheduled_this_month,
        )

        agent_executions_overview_response_schema.additional_properties = d
        return agent_executions_overview_response_schema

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
