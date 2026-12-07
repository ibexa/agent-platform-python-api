from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.response_format import ResponseFormat
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.update_trigger_payload_schema_agent_args_type_0 import (
        UpdateTriggerPayloadSchemaAgentArgsType0,
    )
    from ..models.update_trigger_payload_schema_config import (
        UpdateTriggerPayloadSchemaConfig,
    )


T = TypeVar("T", bound="UpdateTriggerPayloadSchema")


@_attrs_define
class UpdateTriggerPayloadSchema:
    """Request body for updating a trigger.

    `config` is merged into the stored config at the top level: keys present
    in the body overwrite stored values, omitted keys are preserved. This
    makes partial edits possible — in particular sensitive webhook keys
    (`token`, `secret`), which are stripped on read and so can never be
    echoed back by a client. Send an explicit `null` to clear a field. The
    merge happens in `_validate_update_trigger_payload`.
    `agent_args` is optional and behaves like `config`: omit it to keep the
    existing value, or send it (a value, or `null` for "no extra args") to
    replace it. The route distinguishes omitted from explicit via
    `model_fields_set`; the service preserves the existing beat kwargs when
    it's omitted (they aren't persisted on the row).
    `response_format` behaves the same way: omit it to keep the stored format,
    or send it to replace it — including an explicit `null`, which clears the
    override and hands the decision back to the kind of trigger.

        Attributes:
            config (UpdateTriggerPayloadSchemaConfig):
            agent_args (None | Unset | UpdateTriggerPayloadSchemaAgentArgsType0):
            response_format (None | ResponseFormat | Unset): Shape the runs this trigger starts must answer in. Omit to keep
                the stored value; send null to fall back to the default for this kind of trigger
    """

    config: UpdateTriggerPayloadSchemaConfig
    agent_args: None | Unset | UpdateTriggerPayloadSchemaAgentArgsType0 = UNSET
    response_format: None | ResponseFormat | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.update_trigger_payload_schema_agent_args_type_0 import (
            UpdateTriggerPayloadSchemaAgentArgsType0,  # noqa: PLC0415
        )

        config = self.config.to_dict()

        agent_args: dict[str, Any] | None | Unset
        if isinstance(self.agent_args, Unset):
            agent_args = UNSET
        elif isinstance(self.agent_args, UpdateTriggerPayloadSchemaAgentArgsType0):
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
        from ..models.update_trigger_payload_schema_agent_args_type_0 import (
            UpdateTriggerPayloadSchemaAgentArgsType0,  # noqa: PLC0415
        )
        from ..models.update_trigger_payload_schema_config import (
            UpdateTriggerPayloadSchemaConfig,  # noqa: PLC0415
        )

        d = dict(src_dict)
        config = UpdateTriggerPayloadSchemaConfig.from_dict(d.pop("config"))

        def _parse_agent_args(
            data: object,
        ) -> None | Unset | UpdateTriggerPayloadSchemaAgentArgsType0:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                agent_args_type_0 = UpdateTriggerPayloadSchemaAgentArgsType0.from_dict(
                    data
                )

                return agent_args_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UpdateTriggerPayloadSchemaAgentArgsType0, data)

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

        update_trigger_payload_schema = cls(
            config=config,
            agent_args=agent_args,
            response_format=response_format,
        )

        update_trigger_payload_schema.additional_properties = d
        return update_trigger_payload_schema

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
