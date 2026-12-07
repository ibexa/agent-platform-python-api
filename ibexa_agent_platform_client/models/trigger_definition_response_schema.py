from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.trigger_definition_response_schema_config_schema import (
        TriggerDefinitionResponseSchemaConfigSchema,
    )


T = TypeVar("T", bound="TriggerDefinitionResponseSchema")


@_attrs_define
class TriggerDefinitionResponseSchema:
    """Pydantic schema for a trigger definition list item.

    Attributes:
        id (UUID):
        source_id (UUID):
        label (str):
        description (None | str):
        icon_url (None | str):
        categories (list[UUID]):
        config_schema (TriggerDefinitionResponseSchemaConfigSchema):
    """

    id: UUID
    source_id: UUID
    label: str
    description: None | str
    icon_url: None | str
    categories: list[UUID]
    config_schema: TriggerDefinitionResponseSchemaConfigSchema
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        source_id = str(self.source_id)

        label = self.label

        description: None | str
        description = self.description

        icon_url: None | str
        icon_url = self.icon_url

        categories = []
        for categories_item_data in self.categories:
            categories_item = str(categories_item_data)
            categories.append(categories_item)

        config_schema = self.config_schema.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "source_id": source_id,
                "label": label,
                "description": description,
                "icon_url": icon_url,
                "categories": categories,
                "config_schema": config_schema,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.trigger_definition_response_schema_config_schema import (
            TriggerDefinitionResponseSchemaConfigSchema,  # noqa: PLC0415
        )

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        source_id = UUID(d.pop("source_id"))

        label = d.pop("label")

        def _parse_description(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        description = _parse_description(d.pop("description"))

        def _parse_icon_url(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        icon_url = _parse_icon_url(d.pop("icon_url"))

        categories = []
        _categories = d.pop("categories")
        for categories_item_data in _categories:
            categories_item = UUID(categories_item_data)

            categories.append(categories_item)

        config_schema = TriggerDefinitionResponseSchemaConfigSchema.from_dict(
            d.pop("config_schema")
        )

        trigger_definition_response_schema = cls(
            id=id,
            source_id=source_id,
            label=label,
            description=description,
            icon_url=icon_url,
            categories=categories,
            config_schema=config_schema,
        )

        trigger_definition_response_schema.additional_properties = d
        return trigger_definition_response_schema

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
