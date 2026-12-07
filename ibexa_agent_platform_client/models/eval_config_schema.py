from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.eval_metric_config_schema import EvalMetricConfigSchema


T = TypeVar("T", bound="EvalConfigSchema")


@_attrs_define
class EvalConfigSchema:
    """Pydantic schema for an agent's full evaluation configuration.

    Attributes:
        metrics (list[EvalMetricConfigSchema] | Unset):
        sample_size (float | Unset): Percentage of eligible runs that actually get evaluated. Default: 100.0.
    """

    metrics: list[EvalMetricConfigSchema] | Unset = UNSET
    sample_size: float | Unset = 100.0
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        metrics: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.metrics, Unset):
            metrics = []
            for metrics_item_data in self.metrics:
                metrics_item = metrics_item_data.to_dict()
                metrics.append(metrics_item)

        sample_size = self.sample_size

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if metrics is not UNSET:
            field_dict["metrics"] = metrics
        if sample_size is not UNSET:
            field_dict["sample_size"] = sample_size

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.eval_metric_config_schema import EvalMetricConfigSchema  # noqa: PLC0415

        d = dict(src_dict)
        _metrics = d.pop("metrics", UNSET)
        metrics: list[EvalMetricConfigSchema] | Unset = UNSET
        if _metrics is not UNSET:
            metrics = []
            for metrics_item_data in _metrics:
                metrics_item = EvalMetricConfigSchema.from_dict(metrics_item_data)

                metrics.append(metrics_item)

        sample_size = d.pop("sample_size", UNSET)

        eval_config_schema = cls(
            metrics=metrics,
            sample_size=sample_size,
        )

        eval_config_schema.additional_properties = d
        return eval_config_schema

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
