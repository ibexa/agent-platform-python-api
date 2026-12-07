from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="CreditExecutionUsagePeriodSchema")


@_attrs_define
class CreditExecutionUsagePeriodSchema:
    """Credits spent on AGENT_EXECUTION consumption for a single time period.

    Credits carry no currency, so unlike `AgentUsagePeriodSchema`/
    `OrgUsagePeriodSchema` (which may have multiple rows per period, one per
    currency) this is always at most one row per period.

    `execution_credits_spent` and `conversation_credits_spent` are independent
    sums (rows attributed to an execution, and rows attributed to a
    conversation, respectively) — not a mutually exclusive split of
    `credits_spent`. A triggered execution running inside a conversation counts
    toward both, so the two do not in general add up to `credits_spent`.

        Attributes:
            period (str): Period label (e.g. '2024-01-15', '2024-01', '2024')
            credits_spent (str):
            execution_credits_spent (str):
            conversation_credits_spent (str):
    """

    period: str
    credits_spent: str
    execution_credits_spent: str
    conversation_credits_spent: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        period = self.period

        credits_spent = self.credits_spent

        execution_credits_spent = self.execution_credits_spent

        conversation_credits_spent = self.conversation_credits_spent

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "period": period,
                "credits_spent": credits_spent,
                "execution_credits_spent": execution_credits_spent,
                "conversation_credits_spent": conversation_credits_spent,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        period = d.pop("period")

        credits_spent = d.pop("credits_spent")

        execution_credits_spent = d.pop("execution_credits_spent")

        conversation_credits_spent = d.pop("conversation_credits_spent")

        credit_execution_usage_period_schema = cls(
            period=period,
            credits_spent=credits_spent,
            execution_credits_spent=execution_credits_spent,
            conversation_credits_spent=conversation_credits_spent,
        )

        credit_execution_usage_period_schema.additional_properties = d
        return credit_execution_usage_period_schema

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
