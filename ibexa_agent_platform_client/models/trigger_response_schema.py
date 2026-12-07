from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.response_format import ResponseFormat
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.trigger_response_schema_config import TriggerResponseSchemaConfig


T = TypeVar("T", bound="TriggerResponseSchema")


@_attrs_define
class TriggerResponseSchema:
    """Response schema for a trigger.

    Attributes:
        id (UUID):
        organisation_id (int | None):
        agent_id (int | None):
        created_by (None | UUID):
        definition_id (UUID):
        config (TriggerResponseSchemaConfig):
        response_format (None | ResponseFormat | Unset): Shape the runs this trigger starts answer in, or null when it
            uses the default for its kind — TEXT for a manual 'Run now', JSON for a schedule, a webhook or a remote source
    """

    id: UUID
    organisation_id: int | None
    agent_id: int | None
    created_by: None | UUID
    definition_id: UUID
    config: TriggerResponseSchemaConfig
    response_format: None | ResponseFormat | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        organisation_id: int | None
        organisation_id = self.organisation_id

        agent_id: int | None
        agent_id = self.agent_id

        created_by: None | str
        if isinstance(self.created_by, UUID):
            created_by = str(self.created_by)
        else:
            created_by = self.created_by

        definition_id = str(self.definition_id)

        config = self.config.to_dict()

        response_format: None | str | Unset
        if isinstance(self.response_format, Unset):
            response_format = UNSET
        elif isinstance(self.response_format, ResponseFormat):
            response_format = self.response_format.value
        else:
            response_format = self.response_format

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "organisation_id": organisation_id,
                "agent_id": agent_id,
                "created_by": created_by,
                "definition_id": definition_id,
                "config": config,
            }
        )
        if response_format is not UNSET:
            field_dict["response_format"] = response_format

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.trigger_response_schema_config import TriggerResponseSchemaConfig  # noqa: PLC0415

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        def _parse_organisation_id(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        organisation_id = _parse_organisation_id(d.pop("organisation_id"))

        def _parse_agent_id(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        agent_id = _parse_agent_id(d.pop("agent_id"))

        def _parse_created_by(data: object) -> None | UUID:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                created_by_type_0 = UUID(data)

                return created_by_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | UUID, data)

        created_by = _parse_created_by(d.pop("created_by"))

        definition_id = UUID(d.pop("definition_id"))

        config = TriggerResponseSchemaConfig.from_dict(d.pop("config"))

        def _parse_response_format(data: object) -> None | ResponseFormat | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                response_format_type_0 = ResponseFormat(data)

                return response_format_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ResponseFormat | Unset, data)

        response_format = _parse_response_format(d.pop("response_format", UNSET))

        trigger_response_schema = cls(
            id=id,
            organisation_id=organisation_id,
            agent_id=agent_id,
            created_by=created_by,
            definition_id=definition_id,
            config=config,
            response_format=response_format,
        )

        trigger_response_schema.additional_properties = d
        return trigger_response_schema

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
