from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.eval_metric_config_schema_config_type_0 import (
        EvalMetricConfigSchemaConfigType0,
    )


T = TypeVar("T", bound="EvalMetricConfigSchema")


@_attrs_define
class EvalMetricConfigSchema:
    """Pydantic schema for one metric's evaluation configuration.

    Attributes:
        metric_id (str):
        threshold (float): The value this metric must reach to pass, in the metric's own unit/scale (e.g. 80.0 for an
            80% success_rate, 5.0 for a 5-second latency cap, 0.7 for a 0.0-1.0 correctness score). Check GET /metric-
            providers/types for this metric_id's `unit` and `is_maximized` before choosing a threshold.
        weight (float): This metric's contribution to the overall quality score.
        config (EvalMetricConfigSchemaConfigType0 | None | Unset): Metric-specific settings, e.g. a custom rubric or
            expected-tools list.
        is_gate (bool | Unset): If true, the other configured metrics are skipped whenever this one fails. Default:
            False.
        is_maximized (bool | Unset): Only consulted for ad-hoc/custom-rubric metrics with no registered definition (e.g.
            config.rubric metrics like 'verbosity' where a LOW score should pass). Ignored for any metric_id with a
            registered EvaluationMetric — its intrinsic direction always wins (check GET /metric-providers/types). Default:
            True.
    """

    metric_id: str
    threshold: float
    weight: float
    config: EvalMetricConfigSchemaConfigType0 | None | Unset = UNSET
    is_gate: bool | Unset = False
    is_maximized: bool | Unset = True
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.eval_metric_config_schema_config_type_0 import (
            EvalMetricConfigSchemaConfigType0,  # noqa: PLC0415
        )

        metric_id = self.metric_id

        threshold = self.threshold

        weight = self.weight

        config: dict[str, Any] | None | Unset
        if isinstance(self.config, Unset):
            config = UNSET
        elif isinstance(self.config, EvalMetricConfigSchemaConfigType0):
            config = self.config.to_dict()
        else:
            config = self.config

        is_gate = self.is_gate

        is_maximized = self.is_maximized

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "metric_id": metric_id,
                "threshold": threshold,
                "weight": weight,
            }
        )
        if config is not UNSET:
            field_dict["config"] = config
        if is_gate is not UNSET:
            field_dict["is_gate"] = is_gate
        if is_maximized is not UNSET:
            field_dict["is_maximized"] = is_maximized

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.eval_metric_config_schema_config_type_0 import (
            EvalMetricConfigSchemaConfigType0,  # noqa: PLC0415
        )

        d = dict(src_dict)
        metric_id = d.pop("metric_id")

        threshold = d.pop("threshold")

        weight = d.pop("weight")

        def _parse_config(
            data: object,
        ) -> EvalMetricConfigSchemaConfigType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                config_type_0 = EvalMetricConfigSchemaConfigType0.from_dict(data)

                return config_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(EvalMetricConfigSchemaConfigType0 | None | Unset, data)

        config = _parse_config(d.pop("config", UNSET))

        is_gate = d.pop("is_gate", UNSET)

        is_maximized = d.pop("is_maximized", UNSET)

        eval_metric_config_schema = cls(
            metric_id=metric_id,
            threshold=threshold,
            weight=weight,
            config=config,
            is_gate=is_gate,
            is_maximized=is_maximized,
        )

        eval_metric_config_schema.additional_properties = d
        return eval_metric_config_schema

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
