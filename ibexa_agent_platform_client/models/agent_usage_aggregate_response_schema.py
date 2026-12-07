from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.agent_usage_period_schema import AgentUsagePeriodSchema
    from ..models.credit_execution_usage_period_schema import (
        CreditExecutionUsagePeriodSchema,
    )


T = TypeVar("T", bound="AgentUsageAggregateResponseSchema")


@_attrs_define
class AgentUsageAggregateResponseSchema:
    """Aggregated execution usage response.

    Attributes:
        items (list[AgentUsagePeriodSchema]):
        credits_ (list[CreditExecutionUsagePeriodSchema]):
    """

    items: list[AgentUsagePeriodSchema]
    credits_: list[CreditExecutionUsagePeriodSchema]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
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
                "items": items,
                "credits": credits_,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.agent_usage_period_schema import AgentUsagePeriodSchema  # noqa: PLC0415
        from ..models.credit_execution_usage_period_schema import (
            CreditExecutionUsagePeriodSchema,  # noqa: PLC0415
        )

        d = dict(src_dict)
        items = []
        _items = d.pop("items")
        for items_item_data in _items:
            items_item = AgentUsagePeriodSchema.from_dict(items_item_data)

            items.append(items_item)

        credits_ = []
        _credits_ = d.pop("credits")
        for credits_item_data in _credits_:
            credits_item = CreditExecutionUsagePeriodSchema.from_dict(credits_item_data)

            credits_.append(credits_item)

        agent_usage_aggregate_response_schema = cls(
            items=items,
            credits_=credits_,
        )

        agent_usage_aggregate_response_schema.additional_properties = d
        return agent_usage_aggregate_response_schema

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
