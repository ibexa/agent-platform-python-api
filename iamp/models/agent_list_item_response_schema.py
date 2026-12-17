from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.agent_metrics_schema import AgentMetricsSchema


T = TypeVar("T", bound="AgentListItemResponseSchema")


@_attrs_define
class AgentListItemResponseSchema:
    """Pydantic schema for agent list response.

    Attributes:
        id (int):
        organisation_id (int):
        name (str):
        identifier (str):
        agent_type (str):
        is_enabled (bool):
        can_be_subagent (bool):
        is_bookmarked (bool): Whether the current user bookmarked the agent. Bookmarks are personal and list the agent
            first for that user.
        created_by (None | UUID):
        metrics (AgentMetricsSchema): Agent execution metrics.
        description (None | str | Unset):
    """

    id: int
    organisation_id: int
    name: str
    identifier: str
    agent_type: str
    is_enabled: bool
    can_be_subagent: bool
    is_bookmarked: bool
    created_by: None | UUID
    metrics: AgentMetricsSchema
    description: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        organisation_id = self.organisation_id

        name = self.name

        identifier = self.identifier

        agent_type = self.agent_type

        is_enabled = self.is_enabled

        can_be_subagent = self.can_be_subagent

        is_bookmarked = self.is_bookmarked

        created_by: None | str
        if isinstance(self.created_by, UUID):
            created_by = str(self.created_by)
        else:
            created_by = self.created_by

        metrics = self.metrics.to_dict()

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
                "organisation_id": organisation_id,
                "name": name,
                "identifier": identifier,
                "agent_type": agent_type,
                "is_enabled": is_enabled,
                "can_be_subagent": can_be_subagent,
                "is_bookmarked": is_bookmarked,
                "created_by": created_by,
                "metrics": metrics,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.agent_metrics_schema import AgentMetricsSchema  # noqa: PLC0415

        d = dict(src_dict)
        id = d.pop("id")

        organisation_id = d.pop("organisation_id")

        name = d.pop("name")

        identifier = d.pop("identifier")

        agent_type = d.pop("agent_type")

        is_enabled = d.pop("is_enabled")

        can_be_subagent = d.pop("can_be_subagent")

        is_bookmarked = d.pop("is_bookmarked")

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

        metrics = AgentMetricsSchema.from_dict(d.pop("metrics"))

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        agent_list_item_response_schema = cls(
            id=id,
            organisation_id=organisation_id,
            name=name,
            identifier=identifier,
            agent_type=agent_type,
            is_enabled=is_enabled,
            can_be_subagent=can_be_subagent,
            is_bookmarked=is_bookmarked,
            created_by=created_by,
            metrics=metrics,
            description=description,
        )

        agent_list_item_response_schema.additional_properties = d
        return agent_list_item_response_schema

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
