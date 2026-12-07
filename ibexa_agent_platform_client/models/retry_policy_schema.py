from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.retry_policy_type import RetryPolicyType
from ..types import UNSET, Unset

T = TypeVar("T", bound="RetryPolicySchema")


@_attrs_define
class RetryPolicySchema:
    """How agent execution should behave when a run fails.

    A failure is final by default ('fail'); requests may omit the whole
    policy (it defaults to 'fail'), but never `max_attempts` on a 'retry'
    policy: a missing attempt count must not silently retry forever or not
    at all.

        Attributes:
            type_ (RetryPolicyType | Unset): How agent execution should behave when a run fails.

                `FAIL` is the default: a failure is final and reported as such. `RETRY` is
                a positive, named opt-in to re-run the same execution automatically, up to
                `max_attempts` additional times, before it is reported as failed — never
                the absence of a value, so automatic retries can never be granted by a
                forgotten field. Callers branch on `is_fail`/`is_retry`, never on whether
                `max_attempts` happens to be set.
            max_attempts (int | None | Unset): Maximum number of automatic retry attempts. Required when type is 'retry';
                must be omitted when type is 'fail'.
    """

    type_: RetryPolicyType | Unset = UNSET
    max_attempts: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_.value

        max_attempts: int | None | Unset
        if isinstance(self.max_attempts, Unset):
            max_attempts = UNSET
        else:
            max_attempts = self.max_attempts

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if type_ is not UNSET:
            field_dict["type"] = type_
        if max_attempts is not UNSET:
            field_dict["max_attempts"] = max_attempts

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _type_ = d.pop("type", UNSET)
        type_: RetryPolicyType | Unset
        if isinstance(_type_, Unset):
            type_ = UNSET
        else:
            type_ = RetryPolicyType(_type_)

        def _parse_max_attempts(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        max_attempts = _parse_max_attempts(d.pop("max_attempts", UNSET))

        retry_policy_schema = cls(
            type_=type_,
            max_attempts=max_attempts,
        )

        retry_policy_schema.additional_properties = d
        return retry_policy_schema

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
