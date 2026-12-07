from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.knowledge_base_insight_metric_schema import (
        KnowledgeBaseInsightMetricSchema,
    )


T = TypeVar("T", bound="KnowledgeBaseOverviewResponseSchema")


@_attrs_define
class KnowledgeBaseOverviewResponseSchema:
    """Response schema for the Knowledge Base "overview" tab.

    Attributes:
        total_documents (KnowledgeBaseInsightMetricSchema): A single overview metric: its current total, last month's
            baseline, and change.
        content_citations (KnowledgeBaseInsightMetricSchema): A single overview metric: its current total, last month's
            baseline, and change.
        total_drafts (KnowledgeBaseInsightMetricSchema): A single overview metric: its current total, last month's
            baseline, and change.
        stale_drafts (KnowledgeBaseInsightMetricSchema): A single overview metric: its current total, last month's
            baseline, and change.
        failed_documents (KnowledgeBaseInsightMetricSchema): A single overview metric: its current total, last month's
            baseline, and change.
        doubled_documents (KnowledgeBaseInsightMetricSchema): A single overview metric: its current total, last month's
            baseline, and change.
    """

    total_documents: KnowledgeBaseInsightMetricSchema
    content_citations: KnowledgeBaseInsightMetricSchema
    total_drafts: KnowledgeBaseInsightMetricSchema
    stale_drafts: KnowledgeBaseInsightMetricSchema
    failed_documents: KnowledgeBaseInsightMetricSchema
    doubled_documents: KnowledgeBaseInsightMetricSchema
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        total_documents = self.total_documents.to_dict()

        content_citations = self.content_citations.to_dict()

        total_drafts = self.total_drafts.to_dict()

        stale_drafts = self.stale_drafts.to_dict()

        failed_documents = self.failed_documents.to_dict()

        doubled_documents = self.doubled_documents.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "total_documents": total_documents,
                "content_citations": content_citations,
                "total_drafts": total_drafts,
                "stale_drafts": stale_drafts,
                "failed_documents": failed_documents,
                "doubled_documents": doubled_documents,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.knowledge_base_insight_metric_schema import (
            KnowledgeBaseInsightMetricSchema,  # noqa: PLC0415
        )

        d = dict(src_dict)
        total_documents = KnowledgeBaseInsightMetricSchema.from_dict(
            d.pop("total_documents")
        )

        content_citations = KnowledgeBaseInsightMetricSchema.from_dict(
            d.pop("content_citations")
        )

        total_drafts = KnowledgeBaseInsightMetricSchema.from_dict(d.pop("total_drafts"))

        stale_drafts = KnowledgeBaseInsightMetricSchema.from_dict(d.pop("stale_drafts"))

        failed_documents = KnowledgeBaseInsightMetricSchema.from_dict(
            d.pop("failed_documents")
        )

        doubled_documents = KnowledgeBaseInsightMetricSchema.from_dict(
            d.pop("doubled_documents")
        )

        knowledge_base_overview_response_schema = cls(
            total_documents=total_documents,
            content_citations=content_citations,
            total_drafts=total_drafts,
            stale_drafts=stale_drafts,
            failed_documents=failed_documents,
            doubled_documents=doubled_documents,
        )

        knowledge_base_overview_response_schema.additional_properties = d
        return knowledge_base_overview_response_schema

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
