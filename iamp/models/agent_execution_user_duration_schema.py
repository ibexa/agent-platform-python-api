from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AgentExecutionUserDurationSchema")


@_attrs_define
class AgentExecutionUserDurationSchema:
    """One user's execution count and average duration for an agent.

    Attributes:
        user_id (None | UUID): Null groups executions with no attributed creator (e.g. scheduler-triggered runs).
        execution_count (int):
        average_duration_seconds (None | str | Unset):
    """

    user_id: None | UUID
    execution_count: int
    average_duration_seconds: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        user_id: None | str
        if isinstance(self.user_id, UUID):
            user_id = str(self.user_id)
        else:
            user_id = self.user_id

        execution_count = self.execution_count

        average_duration_seconds: None | str | Unset
        if isinstance(self.average_duration_seconds, Unset):
            average_duration_seconds = UNSET
        else:
            average_duration_seconds = self.average_duration_seconds

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "user_id": user_id,
                "execution_count": execution_count,
            }
        )
        if average_duration_seconds is not UNSET:
            field_dict["average_duration_seconds"] = average_duration_seconds

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_user_id(data: object) -> None | UUID:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                user_id_type_0 = UUID(data)

                return user_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | UUID, data)

        user_id = _parse_user_id(d.pop("user_id"))

        execution_count = d.pop("execution_count")

        def _parse_average_duration_seconds(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        average_duration_seconds = _parse_average_duration_seconds(
            d.pop("average_duration_seconds", UNSET)
        )

        agent_execution_user_duration_schema = cls(
            user_id=user_id,
            execution_count=execution_count,
            average_duration_seconds=average_duration_seconds,
        )

        agent_execution_user_duration_schema.additional_properties = d
        return agent_execution_user_duration_schema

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
