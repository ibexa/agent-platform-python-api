from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="ExecutionCreditsBreakdownSchema")


@_attrs_define
class ExecutionCreditsBreakdownSchema:
    """An execution's credits split by what they paid for. Adds up to `credits`.

    Attributes:
        steps (str): What the run's model and MCP calls cost, sub-agents' included, across all of its attempts. The
            credits of its top-level trace steps, of every attempt, add up to it, to within 0.00000001 per step when a rate
            is finer than that. Nested steps are already counted in their delegation's credits
        run_time (str): What the run's duration cost
        run_fee (str): The fee for starting the run
    """

    steps: str
    run_time: str
    run_fee: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        steps = self.steps

        run_time = self.run_time

        run_fee = self.run_fee

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "steps": steps,
                "run_time": run_time,
                "run_fee": run_fee,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        steps = d.pop("steps")

        run_time = d.pop("run_time")

        run_fee = d.pop("run_fee")

        execution_credits_breakdown_schema = cls(
            steps=steps,
            run_time=run_time,
            run_fee=run_fee,
        )

        execution_credits_breakdown_schema.additional_properties = d
        return execution_credits_breakdown_schema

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
