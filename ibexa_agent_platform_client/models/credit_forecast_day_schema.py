from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="CreditForecastDaySchema")


@_attrs_define
class CreditForecastDaySchema:
    """Credits for a single calendar day — either actual or projected.

    Credits carry no currency, so unlike `CostForecastDaySchema` this is always
    exactly one entry per date.

        Attributes:
            date (str): Calendar date in YYYY-MM-DD format
            credits_amount (str):
            is_projection (bool): True when this value is a projected estimate; False when it is a recorded actual
    """

    date: str
    credits_amount: str
    is_projection: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        date = self.date

        credits_amount = self.credits_amount

        is_projection = self.is_projection

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "date": date,
                "credits_amount": credits_amount,
                "is_projection": is_projection,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        date = d.pop("date")

        credits_amount = d.pop("credits_amount")

        is_projection = d.pop("is_projection")

        credit_forecast_day_schema = cls(
            date=date,
            credits_amount=credits_amount,
            is_projection=is_projection,
        )

        credit_forecast_day_schema.additional_properties = d
        return credit_forecast_day_schema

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
