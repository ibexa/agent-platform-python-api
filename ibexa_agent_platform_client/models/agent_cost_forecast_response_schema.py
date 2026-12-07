from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.cost_forecast_day_schema import CostForecastDaySchema
    from ..models.credit_forecast_day_schema import CreditForecastDaySchema


T = TypeVar("T", bound="AgentCostForecastResponseSchema")


@_attrs_define
class AgentCostForecastResponseSchema:
    """Actual daily cost and credits plus end-of-month projection for a specific agent.

    Attributes:
        agent_id (int):
        items (list[CostForecastDaySchema]):
        credits_ (list[CreditForecastDaySchema]):
    """

    agent_id: int
    items: list[CostForecastDaySchema]
    credits_: list[CreditForecastDaySchema]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        agent_id = self.agent_id

        items = []
        for items_item_data in self.items:
            items_item = items_item_data.to_dict()
            items.append(items_item)

        credits_ = []
        for credits_item_data in self.credits_:
            credits_item = credits_item_data.to_dict()
            credits_.append(credits_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "agent_id": agent_id,
                "items": items,
                "credits": credits_,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.cost_forecast_day_schema import CostForecastDaySchema  # noqa: PLC0415
        from ..models.credit_forecast_day_schema import CreditForecastDaySchema  # noqa: PLC0415

        d = dict(src_dict)
        agent_id = d.pop("agent_id")

        items = []
        _items = d.pop("items")
        for items_item_data in _items:
            items_item = CostForecastDaySchema.from_dict(items_item_data)

            items.append(items_item)

        credits_ = []
        _credits_ = d.pop("credits")
        for credits_item_data in _credits_:
            credits_item = CreditForecastDaySchema.from_dict(credits_item_data)

            credits_.append(credits_item)

        agent_cost_forecast_response_schema = cls(
            agent_id=agent_id,
            items=items,
            credits_=credits_,
        )

        agent_cost_forecast_response_schema.additional_properties = d
        return agent_cost_forecast_response_schema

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
