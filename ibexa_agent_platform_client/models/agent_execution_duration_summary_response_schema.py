from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.agent_execution_user_duration_schema import (
        AgentExecutionUserDurationSchema,
    )
    from ..models.execution_duration_stats_schema import ExecutionDurationStatsSchema


T = TypeVar("T", bound="AgentExecutionDurationSummaryResponseSchema")


@_attrs_define
class AgentExecutionDurationSummaryResponseSchema:
    """Duration usage summary response for a single agent.

    Attributes:
        overall (ExecutionDurationStatsSchema): Execution duration statistics.

            Only executions with a recorded duration contribute — see
            `count`'s description.
        by_user (list[AgentExecutionUserDurationSchema]):
    """

    overall: ExecutionDurationStatsSchema
    by_user: list[AgentExecutionUserDurationSchema]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        overall = self.overall.to_dict()

        by_user = []
        for by_user_item_data in self.by_user:
            by_user_item = by_user_item_data.to_dict()
            by_user.append(by_user_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "overall": overall,
                "by_user": by_user,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.agent_execution_user_duration_schema import (
            AgentExecutionUserDurationSchema,  # noqa: PLC0415
        )
        from ..models.execution_duration_stats_schema import (
            ExecutionDurationStatsSchema,  # noqa: PLC0415
        )

        d = dict(src_dict)
        overall = ExecutionDurationStatsSchema.from_dict(d.pop("overall"))

        by_user = []
        _by_user = d.pop("by_user")
        for by_user_item_data in _by_user:
            by_user_item = AgentExecutionUserDurationSchema.from_dict(by_user_item_data)

            by_user.append(by_user_item)

        agent_execution_duration_summary_response_schema = cls(
            overall=overall,
            by_user=by_user,
        )

        agent_execution_duration_summary_response_schema.additional_properties = d
        return agent_execution_duration_summary_response_schema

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
