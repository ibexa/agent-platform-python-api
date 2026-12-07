from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.report_status import ReportStatus

if TYPE_CHECKING:
    from ..models.action_items_block import ActionItemsBlock
    from ..models.bar_chart_block import BarChartBlock
    from ..models.columns_block import ColumnsBlock
    from ..models.data_table_block import DataTableBlock
    from ..models.header_block import HeaderBlock
    from ..models.image_block import ImageBlock
    from ..models.line_chart_block import LineChartBlock
    from ..models.markdown_block import MarkdownBlock
    from ..models.metric_block import MetricBlock
    from ..models.pie_chart_block import PieChartBlock


T = TypeVar("T", bound="ReportResponseSchema")


@_attrs_define
class ReportResponseSchema:
    """Response schema for a single report.

    Attributes:
        id (int):
        organisation_id (int):
        title (str):
        summary (None | str):
        blocks (list[ActionItemsBlock | BarChartBlock | ColumnsBlock | DataTableBlock | HeaderBlock | ImageBlock |
            LineChartBlock | MarkdownBlock | MetricBlock | PieChartBlock]):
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
        execution_id (int | None):
        created_by (None | UUID):
        updated_by (None | UUID):
        created_at (datetime.datetime | None):
        updated_at (datetime.datetime | None):
    """

    id: int
    organisation_id: int
    title: str
    summary: None | str
    blocks: list[
        ActionItemsBlock
        | BarChartBlock
        | ColumnsBlock
        | DataTableBlock
        | HeaderBlock
        | ImageBlock
        | LineChartBlock
        | MarkdownBlock
        | MetricBlock
        | PieChartBlock
    ]
    status: ReportStatus
    owner_id: None | UUID
    agent_id: int | None
    execution_id: int | None
    created_by: None | UUID
    updated_by: None | UUID
    created_at: datetime.datetime | None
    updated_at: datetime.datetime | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.action_items_block import ActionItemsBlock  # noqa: PLC0415
        from ..models.bar_chart_block import BarChartBlock  # noqa: PLC0415
        from ..models.columns_block import ColumnsBlock  # noqa: PLC0415
        from ..models.data_table_block import DataTableBlock  # noqa: PLC0415
        from ..models.header_block import HeaderBlock  # noqa: PLC0415
        from ..models.line_chart_block import LineChartBlock  # noqa: PLC0415
        from ..models.markdown_block import MarkdownBlock  # noqa: PLC0415
        from ..models.metric_block import MetricBlock  # noqa: PLC0415
        from ..models.pie_chart_block import PieChartBlock  # noqa: PLC0415

        id = self.id

        organisation_id = self.organisation_id

        title = self.title

        summary: None | str
        summary = self.summary

        blocks = []
        for blocks_item_data in self.blocks:
            blocks_item: dict[str, Any]
            if isinstance(blocks_item_data, HeaderBlock):
                blocks_item = blocks_item_data.to_dict()
            elif isinstance(blocks_item_data, MarkdownBlock):
                blocks_item = blocks_item_data.to_dict()
            elif isinstance(blocks_item_data, DataTableBlock):
                blocks_item = blocks_item_data.to_dict()
            elif isinstance(blocks_item_data, MetricBlock):
                blocks_item = blocks_item_data.to_dict()
            elif isinstance(blocks_item_data, BarChartBlock):
                blocks_item = blocks_item_data.to_dict()
            elif isinstance(blocks_item_data, PieChartBlock):
                blocks_item = blocks_item_data.to_dict()
            elif isinstance(blocks_item_data, LineChartBlock):
                blocks_item = blocks_item_data.to_dict()
            elif isinstance(blocks_item_data, ActionItemsBlock):
                blocks_item = blocks_item_data.to_dict()
            elif isinstance(blocks_item_data, ColumnsBlock):
                blocks_item = blocks_item_data.to_dict()
            else:
                blocks_item = blocks_item_data.to_dict()

            blocks.append(blocks_item)

        status = self.status.value

        owner_id: None | str
        if isinstance(self.owner_id, UUID):
            owner_id = str(self.owner_id)
        else:
            owner_id = self.owner_id

        agent_id: int | None
        agent_id = self.agent_id

        execution_id: int | None
        execution_id = self.execution_id

        created_by: None | str
        if isinstance(self.created_by, UUID):
            created_by = str(self.created_by)
        else:
            created_by = self.created_by

        updated_by: None | str
        if isinstance(self.updated_by, UUID):
            updated_by = str(self.updated_by)
        else:
            updated_by = self.updated_by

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
                "blocks": blocks,
                "status": status,
                "owner_id": owner_id,
                "agent_id": agent_id,
                "execution_id": execution_id,
                "created_by": created_by,
                "updated_by": updated_by,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.action_items_block import ActionItemsBlock  # noqa: PLC0415
        from ..models.bar_chart_block import BarChartBlock  # noqa: PLC0415
        from ..models.columns_block import ColumnsBlock  # noqa: PLC0415
        from ..models.data_table_block import DataTableBlock  # noqa: PLC0415
        from ..models.header_block import HeaderBlock  # noqa: PLC0415
        from ..models.image_block import ImageBlock  # noqa: PLC0415
        from ..models.line_chart_block import LineChartBlock  # noqa: PLC0415
        from ..models.markdown_block import MarkdownBlock  # noqa: PLC0415
        from ..models.metric_block import MetricBlock  # noqa: PLC0415
        from ..models.pie_chart_block import PieChartBlock  # noqa: PLC0415

        d = dict(src_dict)
        id = d.pop("id")

        organisation_id = d.pop("organisation_id")

        title = d.pop("title")

        def _parse_summary(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        summary = _parse_summary(d.pop("summary"))

        blocks = []
        _blocks = d.pop("blocks")
        for blocks_item_data in _blocks:

            def _parse_blocks_item(
                data: object,
            ) -> (
                ActionItemsBlock
                | BarChartBlock
                | ColumnsBlock
                | DataTableBlock
                | HeaderBlock
                | ImageBlock
                | LineChartBlock
                | MarkdownBlock
                | MetricBlock
                | PieChartBlock
            ):
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    blocks_item_type_0 = HeaderBlock.from_dict(data)

                    return blocks_item_type_0
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    blocks_item_type_1 = MarkdownBlock.from_dict(data)

                    return blocks_item_type_1
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    blocks_item_type_2 = DataTableBlock.from_dict(data)

                    return blocks_item_type_2
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    blocks_item_type_3 = MetricBlock.from_dict(data)

                    return blocks_item_type_3
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    blocks_item_type_4 = BarChartBlock.from_dict(data)

                    return blocks_item_type_4
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    blocks_item_type_5 = PieChartBlock.from_dict(data)

                    return blocks_item_type_5
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    blocks_item_type_6 = LineChartBlock.from_dict(data)

                    return blocks_item_type_6
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    blocks_item_type_7 = ActionItemsBlock.from_dict(data)

                    return blocks_item_type_7
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    blocks_item_type_8 = ColumnsBlock.from_dict(data)

                    return blocks_item_type_8
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                if not isinstance(data, dict):
                    raise TypeError()
                blocks_item_type_9 = ImageBlock.from_dict(data)

                return blocks_item_type_9

            blocks_item = _parse_blocks_item(blocks_item_data)

            blocks.append(blocks_item)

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

        def _parse_execution_id(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        execution_id = _parse_execution_id(d.pop("execution_id"))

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

        def _parse_updated_by(data: object) -> None | UUID:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                updated_by_type_0 = UUID(data)

                return updated_by_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | UUID, data)

        updated_by = _parse_updated_by(d.pop("updated_by"))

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

        report_response_schema = cls(
            id=id,
            organisation_id=organisation_id,
            title=title,
            summary=summary,
            blocks=blocks,
            status=status,
            owner_id=owner_id,
            agent_id=agent_id,
            execution_id=execution_id,
            created_by=created_by,
            updated_by=updated_by,
            created_at=created_at,
            updated_at=updated_at,
        )

        report_response_schema.additional_properties = d
        return report_response_schema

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
