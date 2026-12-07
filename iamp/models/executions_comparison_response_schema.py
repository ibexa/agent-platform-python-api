from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.spend_comparison_basis import SpendComparisonBasis

if TYPE_CHECKING:
    from ..models.executions_window_stats_schema import ExecutionsWindowStatsSchema


T = TypeVar("T", bound="ExecutionsComparisonResponseSchema")


@_attrs_define
class ExecutionsComparisonResponseSchema:
    """Response for the "Execution status comparison" card on the Executions tab:
    an agent's executions in a window against an earlier one, plus the current
    window's average credit cost per execution.

        Attributes:
            current (ExecutionsWindowStatsSchema): Execution totals, success rate and duration stats over one closed date
                window.
            previous (ExecutionsWindowStatsSchema): Execution totals, success rate and duration stats over one closed date
                window.
            compare_to (SpendComparisonBasis): What a spend comparison's previous window is.

                An explicit choice rather than a rule inferred from the shape of the requested
                range: "the range starts on the 1st, so they must mean the previous month"
                would silently change basis when a caller shifted a rolling window by a day.

                The window arithmetic lives on the enum so the two rules are stated in one
                place, next to each other, where they can be compared.
            change (int): Absolute change in total executions against the previous window
            change_ratio (None | str): change as a fraction of the previous window's total, or null when the previous window
                had no executions at all
            average_credit_cost (None | str): Average credits consumed per execution in the current window, or null when the
                window had no executions
    """

    current: ExecutionsWindowStatsSchema
    previous: ExecutionsWindowStatsSchema
    compare_to: SpendComparisonBasis
    change: int
    change_ratio: None | str
    average_credit_cost: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        current = self.current.to_dict()

        previous = self.previous.to_dict()

        compare_to = self.compare_to.value

        change = self.change

        change_ratio: None | str
        change_ratio = self.change_ratio

        average_credit_cost: None | str
        average_credit_cost = self.average_credit_cost

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "current": current,
                "previous": previous,
                "compare_to": compare_to,
                "change": change,
                "change_ratio": change_ratio,
                "average_credit_cost": average_credit_cost,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.executions_window_stats_schema import ExecutionsWindowStatsSchema  # noqa: PLC0415

        d = dict(src_dict)
        current = ExecutionsWindowStatsSchema.from_dict(d.pop("current"))

        previous = ExecutionsWindowStatsSchema.from_dict(d.pop("previous"))

        compare_to = SpendComparisonBasis(d.pop("compare_to"))

        change = d.pop("change")

        def _parse_change_ratio(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        change_ratio = _parse_change_ratio(d.pop("change_ratio"))

        def _parse_average_credit_cost(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        average_credit_cost = _parse_average_credit_cost(d.pop("average_credit_cost"))

        executions_comparison_response_schema = cls(
            current=current,
            previous=previous,
            compare_to=compare_to,
            change=change,
            change_ratio=change_ratio,
            average_credit_cost=average_credit_cost,
        )

        executions_comparison_response_schema.additional_properties = d
        return executions_comparison_response_schema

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
