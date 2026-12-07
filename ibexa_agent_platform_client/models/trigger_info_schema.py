from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.trigger_info_schema_config import TriggerInfoSchemaConfig


T = TypeVar("T", bound="TriggerInfoSchema")


@_attrs_define
class TriggerInfoSchema:
    """Resolved trigger info attached to an execution or aggregate row.

    Attributes:
        id (UUID):
        definition_id (UUID): ID of the trigger's definition (its type)
        label (str): Human-readable trigger definition label
        description (None | str):
        icon_url (None | str):
        config (TriggerInfoSchemaConfig): Trigger config (e.g. schedule fields). Sensitive webhook fields are redacted.
    """

    id: UUID
    definition_id: UUID
    label: str
    description: None | str
    icon_url: None | str
    config: TriggerInfoSchemaConfig
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        definition_id = str(self.definition_id)

        label = self.label

        description: None | str
        description = self.description

        icon_url: None | str
        icon_url = self.icon_url

        config = self.config.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "definition_id": definition_id,
                "label": label,
                "description": description,
                "icon_url": icon_url,
                "config": config,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.trigger_info_schema_config import TriggerInfoSchemaConfig  # noqa: PLC0415

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        definition_id = UUID(d.pop("definition_id"))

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

        config = TriggerInfoSchemaConfig.from_dict(d.pop("config"))

        trigger_info_schema = cls(
            id=id,
            definition_id=definition_id,
            label=label,
            description=description,
            icon_url=icon_url,
            config=config,
        )

        trigger_info_schema.additional_properties = d
        return trigger_info_schema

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
