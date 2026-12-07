from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.response_format import ResponseFormat
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.create_execution_payload_schema_args import (
        CreateExecutionPayloadSchemaArgs,
    )


T = TypeVar("T", bound="CreateExecutionPayloadSchema")


@_attrs_define
class CreateExecutionPayloadSchema:
    """Pydantic schema for agent run request.

    Attributes:
        agent_id (int): Agent ID to run
        args (CreateExecutionPayloadSchemaArgs | Unset): Optional args to pass to the agent during execution
        response_format (None | ResponseFormat | Unset): Shape the run must answer in: JSON for a caller that parses the
            result, TEXT for prose meant to be read. Omit to use the format the agent's 'Run now' trigger is configured for,
            and failing that the default for a manual run, which is TEXT
    """

    agent_id: int
    args: CreateExecutionPayloadSchemaArgs | Unset = UNSET
    response_format: None | ResponseFormat | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        agent_id = self.agent_id

        args: dict[str, Any] | Unset = UNSET
        if not isinstance(self.args, Unset):
            args = self.args.to_dict()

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
            }
        )
        if args is not UNSET:
            field_dict["args"] = args
        if response_format is not UNSET:
            field_dict["response_format"] = response_format

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.create_execution_payload_schema_args import (
            CreateExecutionPayloadSchemaArgs,  # noqa: PLC0415
        )

        d = dict(src_dict)
        agent_id = d.pop("agent_id")

        _args = d.pop("args", UNSET)
        args: CreateExecutionPayloadSchemaArgs | Unset
        if isinstance(_args, Unset):
            args = UNSET
        else:
            args = CreateExecutionPayloadSchemaArgs.from_dict(_args)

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

        create_execution_payload_schema = cls(
            agent_id=agent_id,
            args=args,
            response_format=response_format,
        )

        create_execution_payload_schema.additional_properties = d
        return create_execution_payload_schema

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
