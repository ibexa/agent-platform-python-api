from __future__ import annotations

from collections.abc import Mapping
from typing import (
    Any,
    Literal,
    TypeVar,
    cast,
)

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.budget_scope import BudgetScope
from ..types import UNSET, Unset

T = TypeVar("T", bound="BudgetSchema")


@_attrs_define
class BudgetSchema:
    """Agent budget, denominated in credits.

    An uncapped budget is the named scope 'unlimited', never a null budget or a
    negative amount — a cap can only be lifted by saying so. Requests may omit
    the whole budget (it defaults to unlimited), but never `amount` on a
    'limited' budget: a missing cap must not silently become zero credits.

        Attributes:
            scope (BudgetScope | Unset): Whether an agent's credit spend is capped.

                An uncapped budget is a positive, named value (`UNLIMITED`) — never a
                negative amount, an empty currency, or a missing field — so a cap can never
                be lifted by a value that merely looks absent. Callers branch on
                `is_limited` / `is_unlimited`, never on the amount.
            amount (int | Unset): Budget amount in whole credits. Required when scope is 'limited'; must be 0 (or omitted)
                when scope is 'unlimited'. Default: 0.
            currency (Literal['credits'] | Unset): Always 'credits' — agent budgets are denominated in the platform's
                virtual currency only. Default: 'credits'.
    """

    scope: BudgetScope | Unset = UNSET
    amount: int | Unset = 0
    currency: Literal["credits"] | Unset = "credits"
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        scope: str | Unset = UNSET
        if not isinstance(self.scope, Unset):
            scope = self.scope.value

        amount = self.amount

        currency = self.currency

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if scope is not UNSET:
            field_dict["scope"] = scope
        if amount is not UNSET:
            field_dict["amount"] = amount
        if currency is not UNSET:
            field_dict["currency"] = currency

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _scope = d.pop("scope", UNSET)
        scope: BudgetScope | Unset
        if isinstance(_scope, Unset):
            scope = UNSET
        else:
            scope = BudgetScope(_scope)

        amount = d.pop("amount", UNSET)

        currency = cast(Literal["credits"] | Unset, d.pop("currency", UNSET))
        if currency != "credits" and not isinstance(currency, Unset):
            raise ValueError(f"currency must match const 'credits', got '{currency}'")

        budget_schema = cls(
            scope=scope,
            amount=amount,
            currency=currency,
        )

        budget_schema.additional_properties = d
        return budget_schema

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
