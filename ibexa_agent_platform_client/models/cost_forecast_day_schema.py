from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="CostForecastDaySchema")


@_attrs_define
class CostForecastDaySchema:
    """Cost for a single calendar day — either actual or projected.

    Attributes:
        date (str): Calendar date in YYYY-MM-DD format
        cost_currency (None | str):
        is_projection (bool): True when this value is a projected estimate; False when it is a recorded actual
        cost_amount (None | str | Unset):
    """

    date: str
    cost_currency: None | str
    is_projection: bool
    cost_amount: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        date = self.date

        cost_currency: None | str
        cost_currency = self.cost_currency

        is_projection = self.is_projection

        cost_amount: None | str | Unset
        if isinstance(self.cost_amount, Unset):
            cost_amount = UNSET
        else:
            cost_amount = self.cost_amount

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "date": date,
                "cost_currency": cost_currency,
                "is_projection": is_projection,
            }
        )
        if cost_amount is not UNSET:
            field_dict["cost_amount"] = cost_amount

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        date = d.pop("date")

        def _parse_cost_currency(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        cost_currency = _parse_cost_currency(d.pop("cost_currency"))

        is_projection = d.pop("is_projection")

        def _parse_cost_amount(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cost_amount = _parse_cost_amount(d.pop("cost_amount", UNSET))

        cost_forecast_day_schema = cls(
            date=date,
            cost_currency=cost_currency,
            is_projection=is_projection,
            cost_amount=cost_amount,
        )

        cost_forecast_day_schema.additional_properties = d
        return cost_forecast_day_schema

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
