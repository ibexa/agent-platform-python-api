from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.response_format import ResponseFormat
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.create_trigger_payload_schema_agent_args_type_0 import (
        CreateTriggerPayloadSchemaAgentArgsType0,
    )
    from ..models.create_trigger_payload_schema_config import (
        CreateTriggerPayloadSchemaConfig,
    )


T = TypeVar("T", bound="CreateTriggerPayloadSchema")


@_attrs_define
class CreateTriggerPayloadSchema:
    """Request schema for creating a trigger.

    Attributes:
        agent_id (int):
        definition_id (UUID):
        config (CreateTriggerPayloadSchemaConfig):
        agent_args (CreateTriggerPayloadSchemaAgentArgsType0 | None | Unset):
        response_format (None | ResponseFormat | Unset): Shape the runs this trigger starts must answer in. Omit (or
            send null) to use the default for this kind of trigger: TEXT for a manual 'Run now', JSON for a schedule, a
            webhook or a remote source
    """

    agent_id: int
    definition_id: UUID
    config: CreateTriggerPayloadSchemaConfig
    agent_args: CreateTriggerPayloadSchemaAgentArgsType0 | None | Unset = UNSET
    response_format: None | ResponseFormat | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.create_trigger_payload_schema_agent_args_type_0 import (
            CreateTriggerPayloadSchemaAgentArgsType0,  # noqa: PLC0415
        )

        agent_id = self.agent_id

        definition_id = str(self.definition_id)

        config = self.config.to_dict()

        agent_args: dict[str, Any] | None | Unset
        if isinstance(self.agent_args, Unset):
            agent_args = UNSET
        elif isinstance(self.agent_args, CreateTriggerPayloadSchemaAgentArgsType0):
            agent_args = self.agent_args.to_dict()
        else:
            agent_args = self.agent_args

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
                "agent_id": agent_id,
                "definition_id": definition_id,
                "config": config,
            }
        )
        if agent_args is not UNSET:
            field_dict["agent_args"] = agent_args
        if response_format is not UNSET:
            field_dict["response_format"] = response_format

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.create_trigger_payload_schema_agent_args_type_0 import (
            CreateTriggerPayloadSchemaAgentArgsType0,  # noqa: PLC0415
        )
        from ..models.create_trigger_payload_schema_config import (
            CreateTriggerPayloadSchemaConfig,  # noqa: PLC0415
        )

        d = dict(src_dict)
        agent_id = d.pop("agent_id")

        definition_id = UUID(d.pop("definition_id"))

        config = CreateTriggerPayloadSchemaConfig.from_dict(d.pop("config"))

        def _parse_agent_args(
            data: object,
        ) -> CreateTriggerPayloadSchemaAgentArgsType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                agent_args_type_0 = CreateTriggerPayloadSchemaAgentArgsType0.from_dict(
                    data
                )

                return agent_args_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CreateTriggerPayloadSchemaAgentArgsType0 | None | Unset, data)

        agent_args = _parse_agent_args(d.pop("agent_args", UNSET))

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

        create_trigger_payload_schema = cls(
            agent_id=agent_id,
            definition_id=definition_id,
            config=config,
            agent_args=agent_args,
            response_format=response_format,
        )

        create_trigger_payload_schema.additional_properties = d
        return create_trigger_payload_schema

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
