from __future__ import annotations

from collections.abc import Mapping
from typing import (
    TYPE_CHECKING,
    Any,
    Literal,
    TypeVar,
    cast,
)

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.action_items_block import ActionItemsBlock
    from ..models.bar_chart_block import BarChartBlock
    from ..models.data_table_block import DataTableBlock
    from ..models.header_block import HeaderBlock
    from ..models.image_block import ImageBlock
    from ..models.line_chart_block import LineChartBlock
    from ..models.markdown_block import MarkdownBlock
    from ..models.metric_block import MetricBlock
    from ..models.pie_chart_block import PieChartBlock


T = TypeVar("T", bound="ColumnsBlock")


@_attrs_define
class ColumnsBlock:
    """
    Attributes:
        type_ (Literal['columns']):
        columns (int): Number of columns
        blocks (list[ActionItemsBlock | BarChartBlock | ColumnsBlock | DataTableBlock | HeaderBlock | ImageBlock |
            LineChartBlock | list[ActionItemsBlock | BarChartBlock | ColumnsBlock | DataTableBlock | HeaderBlock |
            ImageBlock | LineChartBlock | MarkdownBlock | MetricBlock | PieChartBlock] | MarkdownBlock | MetricBlock |
            PieChartBlock]): One item per column, in column order. Each item is either a single block or a list of blocks
            for that column.
        id (str | Unset):
        weights (list[int] | None | Unset): Optional proportional width per column as positive integers (e.g. [2, 1] for
            2:1 ratio, [1, 1] for equal columns). Must have the same length as columns. Must be integers — do NOT use floats
            like [0.5, 0.5].
    """

    type_: Literal["columns"]
    columns: int
    blocks: list[
        ActionItemsBlock
        | BarChartBlock
        | ColumnsBlock
        | DataTableBlock
        | HeaderBlock
        | ImageBlock
        | LineChartBlock
        | list[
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
        | MarkdownBlock
        | MetricBlock
        | PieChartBlock
    ]
    id: str | Unset = UNSET
    weights: list[int] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.action_items_block import ActionItemsBlock  # noqa: PLC0415
        from ..models.bar_chart_block import BarChartBlock  # noqa: PLC0415
        from ..models.data_table_block import DataTableBlock  # noqa: PLC0415
        from ..models.header_block import HeaderBlock  # noqa: PLC0415
        from ..models.line_chart_block import LineChartBlock  # noqa: PLC0415
        from ..models.markdown_block import MarkdownBlock  # noqa: PLC0415
        from ..models.metric_block import MetricBlock  # noqa: PLC0415
        from ..models.pie_chart_block import PieChartBlock  # noqa: PLC0415

        type_ = self.type_

        columns = self.columns

        blocks = []
        for blocks_item_data in self.blocks:
            blocks_item: dict[str, Any] | list[dict[str, Any]]
            if isinstance(blocks_item_data, list):
                blocks_item = []
                for blocks_item_type_0_item_data in blocks_item_data:
                    blocks_item_type_0_item: dict[str, Any]
                    if isinstance(blocks_item_type_0_item_data, HeaderBlock):
                        blocks_item_type_0_item = blocks_item_type_0_item_data.to_dict()
                    elif isinstance(blocks_item_type_0_item_data, MarkdownBlock):
                        blocks_item_type_0_item = blocks_item_type_0_item_data.to_dict()
                    elif isinstance(blocks_item_type_0_item_data, DataTableBlock):
                        blocks_item_type_0_item = blocks_item_type_0_item_data.to_dict()
                    elif isinstance(blocks_item_type_0_item_data, MetricBlock):
                        blocks_item_type_0_item = blocks_item_type_0_item_data.to_dict()
                    elif isinstance(blocks_item_type_0_item_data, BarChartBlock):
                        blocks_item_type_0_item = blocks_item_type_0_item_data.to_dict()
                    elif isinstance(blocks_item_type_0_item_data, PieChartBlock):
                        blocks_item_type_0_item = blocks_item_type_0_item_data.to_dict()
                    elif isinstance(blocks_item_type_0_item_data, LineChartBlock):
                        blocks_item_type_0_item = blocks_item_type_0_item_data.to_dict()
                    elif isinstance(blocks_item_type_0_item_data, ActionItemsBlock):
                        blocks_item_type_0_item = blocks_item_type_0_item_data.to_dict()
                    elif isinstance(blocks_item_type_0_item_data, ColumnsBlock):
                        blocks_item_type_0_item = blocks_item_type_0_item_data.to_dict()
                    else:
                        blocks_item_type_0_item = blocks_item_type_0_item_data.to_dict()

                    blocks_item.append(blocks_item_type_0_item)

            elif isinstance(blocks_item_data, HeaderBlock):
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

        id = self.id

        weights: list[int] | None | Unset
        if isinstance(self.weights, Unset):
            weights = UNSET
        elif isinstance(self.weights, list):
            weights = self.weights

        else:
            weights = self.weights

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "type": type_,
                "columns": columns,
                "blocks": blocks,
            }
        )
        if id is not UNSET:
            field_dict["id"] = id
        if weights is not UNSET:
            field_dict["weights"] = weights

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.action_items_block import ActionItemsBlock  # noqa: PLC0415
        from ..models.bar_chart_block import BarChartBlock  # noqa: PLC0415
        from ..models.data_table_block import DataTableBlock  # noqa: PLC0415
        from ..models.header_block import HeaderBlock  # noqa: PLC0415
        from ..models.image_block import ImageBlock  # noqa: PLC0415
        from ..models.line_chart_block import LineChartBlock  # noqa: PLC0415
        from ..models.markdown_block import MarkdownBlock  # noqa: PLC0415
        from ..models.metric_block import MetricBlock  # noqa: PLC0415
        from ..models.pie_chart_block import PieChartBlock  # noqa: PLC0415

        d = dict(src_dict)
        type_ = cast(Literal["columns"], d.pop("type"))
        if type_ != "columns":
            raise ValueError(f"type must match const 'columns', got '{type_}'")

        columns = d.pop("columns")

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
                | list[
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
                | MarkdownBlock
                | MetricBlock
                | PieChartBlock
            ):
                try:
                    if not isinstance(data, list):
                        raise TypeError()
                    blocks_item_type_0 = []
                    _blocks_item_type_0 = data
                    for blocks_item_type_0_item_data in _blocks_item_type_0:

                        def _parse_blocks_item_type_0_item(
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
                                blocks_item_type_0_item_type_0 = HeaderBlock.from_dict(
                                    data
                                )

                                return blocks_item_type_0_item_type_0
                            except (TypeError, ValueError, AttributeError, KeyError):
                                pass
                            try:
                                if not isinstance(data, dict):
                                    raise TypeError()
                                blocks_item_type_0_item_type_1 = (
                                    MarkdownBlock.from_dict(data)
                                )

                                return blocks_item_type_0_item_type_1
                            except (TypeError, ValueError, AttributeError, KeyError):
                                pass
                            try:
                                if not isinstance(data, dict):
                                    raise TypeError()
                                blocks_item_type_0_item_type_2 = (
                                    DataTableBlock.from_dict(data)
                                )

                                return blocks_item_type_0_item_type_2
                            except (TypeError, ValueError, AttributeError, KeyError):
                                pass
                            try:
                                if not isinstance(data, dict):
                                    raise TypeError()
                                blocks_item_type_0_item_type_3 = MetricBlock.from_dict(
                                    data
                                )

                                return blocks_item_type_0_item_type_3
                            except (TypeError, ValueError, AttributeError, KeyError):
                                pass
                            try:
                                if not isinstance(data, dict):
                                    raise TypeError()
                                blocks_item_type_0_item_type_4 = (
                                    BarChartBlock.from_dict(data)
                                )

                                return blocks_item_type_0_item_type_4
                            except (TypeError, ValueError, AttributeError, KeyError):
                                pass
                            try:
                                if not isinstance(data, dict):
                                    raise TypeError()
                                blocks_item_type_0_item_type_5 = (
                                    PieChartBlock.from_dict(data)
                                )

                                return blocks_item_type_0_item_type_5
                            except (TypeError, ValueError, AttributeError, KeyError):
                                pass
                            try:
                                if not isinstance(data, dict):
                                    raise TypeError()
                                blocks_item_type_0_item_type_6 = (
                                    LineChartBlock.from_dict(data)
                                )

                                return blocks_item_type_0_item_type_6
                            except (TypeError, ValueError, AttributeError, KeyError):
                                pass
                            try:
                                if not isinstance(data, dict):
                                    raise TypeError()
                                blocks_item_type_0_item_type_7 = (
                                    ActionItemsBlock.from_dict(data)
                                )

                                return blocks_item_type_0_item_type_7
                            except (TypeError, ValueError, AttributeError, KeyError):
                                pass
                            try:
                                if not isinstance(data, dict):
                                    raise TypeError()
                                blocks_item_type_0_item_type_8 = ColumnsBlock.from_dict(
                                    data
                                )

                                return blocks_item_type_0_item_type_8
                            except (TypeError, ValueError, AttributeError, KeyError):
                                pass
                            if not isinstance(data, dict):
                                raise TypeError()
                            blocks_item_type_0_item_type_9 = ImageBlock.from_dict(data)

                            return blocks_item_type_0_item_type_9

                        blocks_item_type_0_item = _parse_blocks_item_type_0_item(
                            blocks_item_type_0_item_data
                        )

                        blocks_item_type_0.append(blocks_item_type_0_item)

                    return blocks_item_type_0
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    blocks_item_type_1_type_0 = HeaderBlock.from_dict(data)

                    return blocks_item_type_1_type_0
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    blocks_item_type_1_type_1 = MarkdownBlock.from_dict(data)

                    return blocks_item_type_1_type_1
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    blocks_item_type_1_type_2 = DataTableBlock.from_dict(data)

                    return blocks_item_type_1_type_2
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    blocks_item_type_1_type_3 = MetricBlock.from_dict(data)

                    return blocks_item_type_1_type_3
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    blocks_item_type_1_type_4 = BarChartBlock.from_dict(data)

                    return blocks_item_type_1_type_4
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    blocks_item_type_1_type_5 = PieChartBlock.from_dict(data)

                    return blocks_item_type_1_type_5
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    blocks_item_type_1_type_6 = LineChartBlock.from_dict(data)

                    return blocks_item_type_1_type_6
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    blocks_item_type_1_type_7 = ActionItemsBlock.from_dict(data)

                    return blocks_item_type_1_type_7
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    blocks_item_type_1_type_8 = ColumnsBlock.from_dict(data)

                    return blocks_item_type_1_type_8
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                if not isinstance(data, dict):
                    raise TypeError()
                blocks_item_type_1_type_9 = ImageBlock.from_dict(data)

                return blocks_item_type_1_type_9

            blocks_item = _parse_blocks_item(blocks_item_data)

            blocks.append(blocks_item)

        id = d.pop("id", UNSET)

        def _parse_weights(data: object) -> list[int] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                weights_type_0 = cast(list[int], data)

                return weights_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[int] | None | Unset, data)

        weights = _parse_weights(d.pop("weights", UNSET))

        columns_block = cls(
            type_=type_,
            columns=columns,
            blocks=blocks,
            id=id,
            weights=weights,
        )

        columns_block.additional_properties = d
        return columns_block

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
