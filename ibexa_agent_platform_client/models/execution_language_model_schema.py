from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="ExecutionLanguageModelSchema")


@_attrs_define
class ExecutionLanguageModelSchema:
    """The model the execution's agent runs on.

    Attributes:
        model_id (None | str): Model identifier as the provider names it, e.g. 'gpt-4o'
        provider_name (None | str): Name of the configured provider
        provider_type (None | str): Provider family, e.g. 'openai' or 'anthropic'
    """

    model_id: None | str
    provider_name: None | str
    provider_type: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        model_id: None | str
        model_id = self.model_id

        provider_name: None | str
        provider_name = self.provider_name

        provider_type: None | str
        provider_type = self.provider_type

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "model_id": model_id,
                "provider_name": provider_name,
                "provider_type": provider_type,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_model_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        model_id = _parse_model_id(d.pop("model_id"))

        def _parse_provider_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        provider_name = _parse_provider_name(d.pop("provider_name"))

        def _parse_provider_type(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        provider_type = _parse_provider_type(d.pop("provider_type"))

        execution_language_model_schema = cls(
            model_id=model_id,
            provider_name=provider_name,
            provider_type=provider_type,
        )

        execution_language_model_schema.additional_properties = d
        return execution_language_model_schema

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
