from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="ExecutionStatusPeriodSchema")


@_attrs_define
class ExecutionStatusPeriodSchema:
    """Execution status counts for a single time period.

    Attributes:
        period (str): Period label (e.g. '2024-01-15', '2024-01', '2024')
        pending (int):
        started (int):
        success (int):
        failure (int):
        canceled (int):
    """

    period: str
    pending: int
    started: int
    success: int
    failure: int
    canceled: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        period = self.period

        pending = self.pending

        started = self.started

        success = self.success

        failure = self.failure

        canceled = self.canceled

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "period": period,
                "pending": pending,
                "started": started,
                "success": success,
                "failure": failure,
                "canceled": canceled,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        period = d.pop("period")

        pending = d.pop("pending")

        started = d.pop("started")

        success = d.pop("success")

        failure = d.pop("failure")

        canceled = d.pop("canceled")

        execution_status_period_schema = cls(
            period=period,
            pending=pending,
            started=started,
            success=success,
            failure=failure,
            canceled=canceled,
        )

        execution_status_period_schema.additional_properties = d
        return execution_status_period_schema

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
