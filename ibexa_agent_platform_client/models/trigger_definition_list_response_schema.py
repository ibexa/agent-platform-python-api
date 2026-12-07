from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.trigger_definition_response_schema import (
        TriggerDefinitionResponseSchema,
    )


T = TypeVar("T", bound="TriggerDefinitionListResponseSchema")


@_attrs_define
class TriggerDefinitionListResponseSchema:
    """Pydantic schema for the trigger definition list response.

    Attributes:
        definitions (list[TriggerDefinitionResponseSchema]):
        total_count (int):
    """

    definitions: list[TriggerDefinitionResponseSchema]
    total_count: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        definitions = []
        for definitions_item_data in self.definitions:
            definitions_item = definitions_item_data.to_dict()
            definitions.append(definitions_item)

        total_count = self.total_count

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "definitions": definitions,
                "total_count": total_count,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.trigger_definition_response_schema import (
            TriggerDefinitionResponseSchema,  # noqa: PLC0415
        )

        d = dict(src_dict)
        definitions = []
        _definitions = d.pop("definitions")
        for definitions_item_data in _definitions:
            definitions_item = TriggerDefinitionResponseSchema.from_dict(
                definitions_item_data
            )

            definitions.append(definitions_item)

        total_count = d.pop("total_count")

        trigger_definition_list_response_schema = cls(
            definitions=definitions,
            total_count=total_count,
        )

        trigger_definition_list_response_schema.additional_properties = d
        return trigger_definition_list_response_schema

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
