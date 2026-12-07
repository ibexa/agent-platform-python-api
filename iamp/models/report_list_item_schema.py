from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.report_status import ReportStatus

if TYPE_CHECKING:
    from ..models.report_agent_schema import ReportAgentSchema
    from ..models.report_user_schema import ReportUserSchema


T = TypeVar("T", bound="ReportListItemSchema")


@_attrs_define
class ReportListItemSchema:
    """Response schema for a report in a list.

    Attributes:
        id (int):
        organisation_id (int):
        title (str):
        summary (None | str):
        status (ReportStatus): Enum representing the status of a report.

            State machine with four operations:
            - submit_for_review: DRAFT -> IN_REVIEW
            - publish: IN_REVIEW -> PUBLISHED
            - unpublish: PUBLISHED -> IN_REVIEW
            - return_to_draft: IN_REVIEW -> DRAFT, or PUBLISHED -> DRAFT

            Status flow: DRAFT <-> IN_REVIEW <-> PUBLISHED, with a direct
            PUBLISHED -> DRAFT shortcut via return_to_draft.

            - DRAFT: Report is being authored and not yet submitted for review
            - IN_REVIEW: Report is under review before publication
            - PUBLISHED: Report is published
        owner_id (None | UUID):
        agent_id (int | None):
        owner (None | ReportUserSchema):
        agent (None | ReportAgentSchema):
        execution_id (int | None):
        created_at (datetime.datetime | None):
        updated_at (datetime.datetime | None):
    """

    id: int
    organisation_id: int
    title: str
    summary: None | str
    status: ReportStatus
    owner_id: None | UUID
    agent_id: int | None
    owner: None | ReportUserSchema
    agent: None | ReportAgentSchema
    execution_id: int | None
    created_at: datetime.datetime | None
    updated_at: datetime.datetime | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.report_agent_schema import ReportAgentSchema  # noqa: PLC0415
        from ..models.report_user_schema import ReportUserSchema  # noqa: PLC0415

        id = self.id

        organisation_id = self.organisation_id

        title = self.title

        summary: None | str
        summary = self.summary

        status = self.status.value

        owner_id: None | str
        if isinstance(self.owner_id, UUID):
            owner_id = str(self.owner_id)
        else:
            owner_id = self.owner_id

        agent_id: int | None
        agent_id = self.agent_id

        owner: dict[str, Any] | None
        if isinstance(self.owner, ReportUserSchema):
            owner = self.owner.to_dict()
        else:
            owner = self.owner

        agent: dict[str, Any] | None
        if isinstance(self.agent, ReportAgentSchema):
            agent = self.agent.to_dict()
        else:
            agent = self.agent

        execution_id: int | None
        execution_id = self.execution_id

        created_at: None | str
        if isinstance(self.created_at, datetime.datetime):
            created_at = self.created_at.isoformat()
        else:
            created_at = self.created_at

        updated_at: None | str
        if isinstance(self.updated_at, datetime.datetime):
            updated_at = self.updated_at.isoformat()
        else:
            updated_at = self.updated_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "organisation_id": organisation_id,
                "title": title,
                "summary": summary,
                "status": status,
                "owner_id": owner_id,
                "agent_id": agent_id,
                "owner": owner,
                "agent": agent,
                "execution_id": execution_id,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.report_agent_schema import ReportAgentSchema  # noqa: PLC0415
        from ..models.report_user_schema import ReportUserSchema  # noqa: PLC0415

        d = dict(src_dict)
        id = d.pop("id")

        organisation_id = d.pop("organisation_id")

        title = d.pop("title")

        def _parse_summary(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        summary = _parse_summary(d.pop("summary"))

        status = ReportStatus(d.pop("status"))

        def _parse_owner_id(data: object) -> None | UUID:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                owner_id_type_0 = UUID(data)

                return owner_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | UUID, data)

        owner_id = _parse_owner_id(d.pop("owner_id"))

        def _parse_agent_id(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        agent_id = _parse_agent_id(d.pop("agent_id"))

        def _parse_owner(data: object) -> None | ReportUserSchema:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                owner_type_0 = ReportUserSchema.from_dict(data)

                return owner_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ReportUserSchema, data)

        owner = _parse_owner(d.pop("owner"))

        def _parse_agent(data: object) -> None | ReportAgentSchema:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                agent_type_0 = ReportAgentSchema.from_dict(data)

                return agent_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ReportAgentSchema, data)

        agent = _parse_agent(d.pop("agent"))

        def _parse_execution_id(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        execution_id = _parse_execution_id(d.pop("execution_id"))

        def _parse_created_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                created_at_type_0 = datetime.datetime.fromisoformat(data)

                return created_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        created_at = _parse_created_at(d.pop("created_at"))

        def _parse_updated_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                updated_at_type_0 = datetime.datetime.fromisoformat(data)

                return updated_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        updated_at = _parse_updated_at(d.pop("updated_at"))

        report_list_item_schema = cls(
            id=id,
            organisation_id=organisation_id,
            title=title,
            summary=summary,
            status=status,
            owner_id=owner_id,
            agent_id=agent_id,
            owner=owner,
            agent=agent,
            execution_id=execution_id,
            created_at=created_at,
            updated_at=updated_at,
        )

        report_list_item_schema.additional_properties = d
        return report_list_item_schema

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
