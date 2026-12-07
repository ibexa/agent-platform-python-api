from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="ImpactMetricSchema")


@_attrs_define
class ImpactMetricSchema:
    """The impact (ROI) one run of the agent generates.

    All three fields are required together — there is no partial state such as
    a value with no unit. An agent with no impact metric configured omits this
    field entirely (or sends it as `null`) rather than sending a partial object.

        Attributes:
            metric_type (str): Kind of impact this agent generates per run, e.g. 'Saved time', 'Saved money', 'Resolved
                issues', 'New leads'.
            value (int): Impact generated per run, denominated in 'unit'.
            unit (str): Unit 'value' is denominated in, e.g. 'min', 'hours', 'EUR', 'leads'.
    """

    metric_type: str
    value: int
    unit: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        metric_type = self.metric_type

        value = self.value

        unit = self.unit

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "metric_type": metric_type,
                "value": value,
                "unit": unit,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        metric_type = d.pop("metric_type")

        value = d.pop("value")

        unit = d.pop("unit")

        impact_metric_schema = cls(
            metric_type=metric_type,
            value=value,
            unit=unit,
        )

        impact_metric_schema.additional_properties = d
        return impact_metric_schema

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
