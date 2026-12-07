from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ExecutionUsageSchema")


@_attrs_define
class ExecutionUsageSchema:
    """Token usage and cost data for a completed execution.

    Attributes:
        tokens_input (int):
        tokens_output (int):
        tokens_cache_read (int):
        tokens_cache_write (int):
        tokens_audio_input (int):
        tokens_audio_output (int):
        cost_currency (None | str):
        cost_amount (None | str | Unset):
    """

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

        execution_usage_schema = cls(
            tokens_input=tokens_input,
            tokens_output=tokens_output,
            tokens_cache_read=tokens_cache_read,
            tokens_cache_write=tokens_cache_write,
            tokens_audio_input=tokens_audio_input,
            tokens_audio_output=tokens_audio_output,
            cost_currency=cost_currency,
            cost_amount=cost_amount,
        )

        execution_usage_schema.additional_properties = d
        return execution_usage_schema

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
