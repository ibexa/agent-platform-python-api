from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.knowledge_node_response_schema import KnowledgeNodeResponseSchema


T = TypeVar("T", bound="KnowledgeNodeListResponseSchema")


@_attrs_define
class KnowledgeNodeListResponseSchema:
    """Schema for a flat list of nodes (roots or a node's children).

    Attributes:
        nodes (list[KnowledgeNodeResponseSchema]):
        total_count (int):
    """

    nodes: list[KnowledgeNodeResponseSchema]
    total_count: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        nodes = []
        for nodes_item_data in self.nodes:
            nodes_item = nodes_item_data.to_dict()
            nodes.append(nodes_item)

        total_count = self.total_count

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "nodes": nodes,
                "total_count": total_count,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.knowledge_node_response_schema import KnowledgeNodeResponseSchema  # noqa: PLC0415

        d = dict(src_dict)
        nodes = []
        _nodes = d.pop("nodes")
        for nodes_item_data in _nodes:
            nodes_item = KnowledgeNodeResponseSchema.from_dict(nodes_item_data)

            nodes.append(nodes_item)

        total_count = d.pop("total_count")

        knowledge_node_list_response_schema = cls(
            nodes=nodes,
            total_count=total_count,
        )

        knowledge_node_list_response_schema.additional_properties = d
        return knowledge_node_list_response_schema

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
