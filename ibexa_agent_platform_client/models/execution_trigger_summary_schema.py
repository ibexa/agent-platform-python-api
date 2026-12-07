from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.trigger_type import TriggerType
from ..types import UNSET, Unset

T = TypeVar("T", bound="ExecutionTriggerSummarySchema")


@_attrs_define
class ExecutionTriggerSummarySchema:
    """Which trigger started an execution, without the trigger's own settings.

    What the executions list serves. Reading the settings means reading the
    trigger row, one query per execution, which across a page would be one per
    row — so they are offered by the single-execution endpoints only, as
    `ExecutionTriggerSchema`.

        Attributes:
            id (None | UUID): ID of the individual trigger that fired this run, or null once that trigger has been deleted
            definition_id (None | UUID): ID of the trigger definition — the kind of trigger — as listed by GET
                /triggers/definitions
            type_ (TriggerType): Coarse bucket a snapshotted `trigger_definition_id` maps to.

                Scheduler alone has six definition ids (one per cadence), all of which
                bucket to SCHEDULER — this is "how was it started", not "which specific
                trigger fired" (see `top_triggers_by_execution_count` for the latter).
            label (None | str): Human-readable name of the trigger definition, or null when the catalog does not know it
            description (None | str | Unset): What this kind of trigger does
    """

    id: None | UUID
    definition_id: None | UUID
    type_: TriggerType
    label: None | str
    description: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id: None | str
        if isinstance(self.id, UUID):
            id = str(self.id)
        else:
            id = self.id

        definition_id: None | str
        if isinstance(self.definition_id, UUID):
            definition_id = str(self.definition_id)
        else:
            definition_id = self.definition_id

        type_ = self.type_.value

        label: None | str
        label = self.label

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "definition_id": definition_id,
                "type": type_,
                "label": label,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_id(data: object) -> None | UUID:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                id_type_0 = UUID(data)

                return id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | UUID, data)

        id = _parse_id(d.pop("id"))

        def _parse_definition_id(data: object) -> None | UUID:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                definition_id_type_0 = UUID(data)

                return definition_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | UUID, data)

        definition_id = _parse_definition_id(d.pop("definition_id"))

        type_ = TriggerType(d.pop("type"))

        def _parse_label(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        label = _parse_label(d.pop("label"))

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        execution_trigger_summary_schema = cls(
            id=id,
            definition_id=definition_id,
            type_=type_,
            label=label,
            description=description,
        )

        execution_trigger_summary_schema.additional_properties = d
        return execution_trigger_summary_schema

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
