from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AgentUsagePeriodSchema")


@_attrs_define
class AgentUsagePeriodSchema:
    """Aggregated token and cost usage for a single time period and agent.

    Attributes:
        period (str): Period label (e.g. '2024-01-15', '2024-01', '2024')
        agent_id (int): Agent ID
        tokens_input (int):
        tokens_output (int):
        tokens_cache_read (int):
        tokens_cache_write (int):
        tokens_audio_input (int):
        tokens_audio_output (int):
        cost_currency (None | str):
        cost_amount (None | str | Unset):
    """

    period: str
    agent_id: int
    tokens_input: int
    tokens_output: int
    tokens_cache_read: int
    tokens_cache_write: int
    tokens_audio_input: int
    tokens_audio_output: int
    cost_currency: None | str
    cost_amount: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        period = self.period

        agent_id = self.agent_id

        tokens_input = self.tokens_input

        tokens_output = self.tokens_output

        tokens_cache_read = self.tokens_cache_read

        tokens_cache_write = self.tokens_cache_write

        tokens_audio_input = self.tokens_audio_input

        tokens_audio_output = self.tokens_audio_output

        cost_currency: None | str
        cost_currency = self.cost_currency

        cost_amount: None | str | Unset
        if isinstance(self.cost_amount, Unset):
            cost_amount = UNSET
        else:
            cost_amount = self.cost_amount

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "period": period,
                "agent_id": agent_id,
                "tokens_input": tokens_input,
                "tokens_output": tokens_output,
                "tokens_cache_read": tokens_cache_read,
                "tokens_cache_write": tokens_cache_write,
                "tokens_audio_input": tokens_audio_input,
                "tokens_audio_output": tokens_audio_output,
                "cost_currency": cost_currency,
            }
        )
        if cost_amount is not UNSET:
            field_dict["cost_amount"] = cost_amount

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        period = d.pop("period")

        agent_id = d.pop("agent_id")

        tokens_input = d.pop("tokens_input")

        tokens_output = d.pop("tokens_output")

        tokens_cache_read = d.pop("tokens_cache_read")

        tokens_cache_write = d.pop("tokens_cache_write")

        tokens_audio_input = d.pop("tokens_audio_input")

        tokens_audio_output = d.pop("tokens_audio_output")

        def _parse_cost_currency(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        cost_currency = _parse_cost_currency(d.pop("cost_currency"))

        def _parse_cost_amount(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cost_amount = _parse_cost_amount(d.pop("cost_amount", UNSET))

        agent_usage_period_schema = cls(
            period=period,
            agent_id=agent_id,
            tokens_input=tokens_input,
            tokens_output=tokens_output,
            tokens_cache_read=tokens_cache_read,
            tokens_cache_write=tokens_cache_write,
            tokens_audio_input=tokens_audio_input,
            tokens_audio_output=tokens_audio_output,
            cost_currency=cost_currency,
            cost_amount=cost_amount,
        )

        agent_usage_period_schema.additional_properties = d
        return agent_usage_period_schema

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
