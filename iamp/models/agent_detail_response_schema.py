from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.agent_memory_access import AgentMemoryAccess
from ..models.agent_memory_scope import AgentMemoryScope
from ..models.context_window_strategy import ContextWindowStrategy
from ..models.knowledge_base_scope import KnowledgeBaseScope
from ..models.skill_scope import SkillScope
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.agent_detail_response_schema_input_schema_type_0 import (
        AgentDetailResponseSchemaInputSchemaType0,
    )
    from ..models.agent_detail_response_schema_output_schema_type_0 import (
        AgentDetailResponseSchemaOutputSchemaType0,
    )
    from ..models.agent_metrics_schema import AgentMetricsSchema
    from ..models.agent_skill_response_schema import AgentSkillResponseSchema
    from ..models.budget_schema import BudgetSchema
    from ..models.eval_config_schema import EvalConfigSchema
    from ..models.impact_metric_schema import ImpactMetricSchema
    from ..models.retry_policy_schema import RetryPolicySchema


T = TypeVar("T", bound="AgentDetailResponseSchema")


@_attrs_define
class AgentDetailResponseSchema:
    """Pydantic schema for the agent detail (GET) response, including metrics.

    Attributes:
        id (int):
        organisation_id (int):
        name (str):
        identifier (str):
        instruction (str):
        is_enabled (bool):
        can_be_subagent (bool):
        is_bookmarked (bool): Whether the current user bookmarked the agent. Bookmarks are personal and list the agent
            first for that user.
        budget (BudgetSchema): Agent budget, denominated in credits.

            An uncapped budget is the named scope 'unlimited', never a null budget or a
            negative amount — a cap can only be lifted by saying so. Requests may omit
            the whole budget (it defaults to unlimited), but never `amount` on a
            'limited' budget: a missing cap must not silently become zero credits.
        retry_policy (RetryPolicySchema): How agent execution should behave when a run fails.

            A failure is final by default ('fail'); requests may omit the whole
            policy (it defaults to 'fail'), but never `max_attempts` on a 'retry'
            policy: a missing attempt count must not silently retry forever or not
            at all.
        created_by (None | UUID):
        knowledge_base_scope (KnowledgeBaseScope): How much of the organisation's knowledge base an agent may access.

            The default is `NONE` (no access): access is a deliberate opt-in, so linking
            the knowledge-base tools to an agent never silently grants the whole KB.
            Whole-KB access is a positive, named value (`ALL`) — never the absence of a
            branch — so it can never be granted by a forgotten field. Enforcement branches
            on `is_none` / `is_all` / `is_branch`, never on whether a node id happens to be
            set.
        metrics (AgentMetricsSchema): Agent execution metrics.
        description (None | str | Unset):
        language_model_provider_id (int | None | Unset):
        model_id (None | str | Unset):
        is_model_valid (bool | None | Unset):
        input_schema (AgentDetailResponseSchemaInputSchemaType0 | None | Unset): JSON Schema describing the expected
            input structure for this agent.
        output_schema (AgentDetailResponseSchemaOutputSchemaType0 | None | Unset): JSON Schema describing the expected
            output structure for this agent.
        knowledge_base_node_ids (list[int] | Unset): Folder nodes the agent's knowledge-base access is confined to. Non-
            empty only when scope is 'branch'.
        skill_scope (SkillScope | Unset): Which knowledge-base skills an agent may load at run time.

            The default is `NONE` (no skills): skills are a deliberate opt-in. `ALL`
            and `BRANCH` discover the organisation's published skills (all of them, or
            those under the chosen folders), so a skill published there later becomes
            available without editing the agent. `EXPLICIT` uses exactly the chosen
            skills. Independent of `KnowledgeBaseScope`: reading documents and following
            skills are separate grants. Enforcement branches on the named value, never
            on whether some ids happen to be set.
        skill_branch_node_ids (list[int] | Unset): Folder nodes whose published skills the agent may use. Non-empty only
            when `skill_scope` is 'branch'.
        skills (list[AgentSkillResponseSchema] | Unset): The knowledge-base skills the agent may load, ordered by name,
            with the published description the agent is served. For 'explicit', the chosen skills: send their `node_id`s as
            `skill_node_ids` to change them. For 'all' and 'branch', the skills the agent finds right now, exactly as a run
            would offer them (at most 20); this changes as skills are published or deleted. Empty for 'none'.
        skills_truncated (bool | Unset): True when 'all' or 'branch' finds more skills than an agent is offered, so some
            published skills are left out of `skills` and of the agent's runs. Narrow the branch, or choose skills
            explicitly, to control which ones it gets. Default: False.
        eval_config (EvalConfigSchema | None | Unset): Metrics this agent is evaluated against, with per-metric
            thresholds and weights.
        graph_recursion_limit (int | None | Unset): Per-agent override for the LangGraph recursion limit (max steps in
            the tool-calling loop). Must not exceed the platform cap (100). If null, LangGraph's own default (25) is used.
        context_window_strategy (ContextWindowStrategy | Unset): How an agent behaves when its conversation approaches
            the model's context window.

            The default is `STOP` (today's behavior): the run simply fails once the
            provider rejects an over-length request. The other two values opt into one
            of LangChain's built-in middlewares that keep a long conversation going —
            `CONTEXT_EDITING` clears old tool results, `SUMMARIZATION` replaces older
            messages with an LLM-generated summary. Callers branch on `is_stop` /
            `is_context_editing` / `is_summarization`, never on comparing the raw value.
        agents_catalog_entry_id (int | None | Unset): Optional reference to the agents catalog entry this agent was
            created from. Used to track catalog template popularity.
        impact_metric (ImpactMetricSchema | None | Unset): The impact (ROI) one run of this agent generates. Null when
            no impact metric is configured.
        memory_scope (AgentMemoryScope | Unset): How much of the long-term memory system an agent may reach.

            Distinct from `app.domain.agent_memory.value_object.MemoryScopeType`
            (GLOBAL/ORGANISATION/USER), which says whose memory an *entry* belongs
            to. This says how far one agent's own reach extends. `ORGANISATION`
            always includes `USER` - an agent writes only to its own user rung
            (`AgentMemoryStore.default_write_scope`), so an agent that could not
            read that rung back could not recall what it just remembered.
        memory_access (AgentMemoryAccess | Unset): Whether an agent may only recall memory, or also write/forget it.
    """

    id: int
    organisation_id: int
    name: str
    identifier: str
    instruction: str
    is_enabled: bool
    can_be_subagent: bool
    is_bookmarked: bool
    budget: BudgetSchema
    retry_policy: RetryPolicySchema
    created_by: None | UUID
    knowledge_base_scope: KnowledgeBaseScope
    metrics: AgentMetricsSchema
    description: None | str | Unset = UNSET
    language_model_provider_id: int | None | Unset = UNSET
    model_id: None | str | Unset = UNSET
    is_model_valid: bool | None | Unset = UNSET
    input_schema: AgentDetailResponseSchemaInputSchemaType0 | None | Unset = UNSET
    output_schema: AgentDetailResponseSchemaOutputSchemaType0 | None | Unset = UNSET
    knowledge_base_node_ids: list[int] | Unset = UNSET
    skill_scope: SkillScope | Unset = UNSET
    skill_branch_node_ids: list[int] | Unset = UNSET
    skills: list[AgentSkillResponseSchema] | Unset = UNSET
    skills_truncated: bool | Unset = False
    eval_config: EvalConfigSchema | None | Unset = UNSET
    graph_recursion_limit: int | None | Unset = UNSET
    context_window_strategy: ContextWindowStrategy | Unset = UNSET
    agents_catalog_entry_id: int | None | Unset = UNSET
    impact_metric: ImpactMetricSchema | None | Unset = UNSET
    memory_scope: AgentMemoryScope | Unset = UNSET
    memory_access: AgentMemoryAccess | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.agent_detail_response_schema_input_schema_type_0 import (
            AgentDetailResponseSchemaInputSchemaType0,  # noqa: PLC0415
        )
        from ..models.agent_detail_response_schema_output_schema_type_0 import (
            AgentDetailResponseSchemaOutputSchemaType0,  # noqa: PLC0415
        )
        from ..models.eval_config_schema import EvalConfigSchema  # noqa: PLC0415
        from ..models.impact_metric_schema import ImpactMetricSchema  # noqa: PLC0415

        id = self.id

        organisation_id = self.organisation_id

        name = self.name

        identifier = self.identifier

        instruction = self.instruction

        is_enabled = self.is_enabled

        can_be_subagent = self.can_be_subagent

        is_bookmarked = self.is_bookmarked

        budget = self.budget.to_dict()

        retry_policy = self.retry_policy.to_dict()

        created_by: None | str
        if isinstance(self.created_by, UUID):
            created_by = str(self.created_by)
        else:
            created_by = self.created_by

        knowledge_base_scope = self.knowledge_base_scope.value

        metrics = self.metrics.to_dict()

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        language_model_provider_id: int | None | Unset
        if isinstance(self.language_model_provider_id, Unset):
            language_model_provider_id = UNSET
        else:
            language_model_provider_id = self.language_model_provider_id

        model_id: None | str | Unset
        if isinstance(self.model_id, Unset):
            model_id = UNSET
        else:
            model_id = self.model_id

        is_model_valid: bool | None | Unset
        if isinstance(self.is_model_valid, Unset):
            is_model_valid = UNSET
        else:
            is_model_valid = self.is_model_valid

        input_schema: dict[str, Any] | None | Unset
        if isinstance(self.input_schema, Unset):
            input_schema = UNSET
        elif isinstance(self.input_schema, AgentDetailResponseSchemaInputSchemaType0):
            input_schema = self.input_schema.to_dict()
        else:
            input_schema = self.input_schema

        output_schema: dict[str, Any] | None | Unset
        if isinstance(self.output_schema, Unset):
            output_schema = UNSET
        elif isinstance(self.output_schema, AgentDetailResponseSchemaOutputSchemaType0):
            output_schema = self.output_schema.to_dict()
        else:
            output_schema = self.output_schema

        knowledge_base_node_ids: list[int] | Unset = UNSET
        if not isinstance(self.knowledge_base_node_ids, Unset):
            knowledge_base_node_ids = self.knowledge_base_node_ids

        skill_scope: str | Unset = UNSET
        if not isinstance(self.skill_scope, Unset):
            skill_scope = self.skill_scope.value

        skill_branch_node_ids: list[int] | Unset = UNSET
        if not isinstance(self.skill_branch_node_ids, Unset):
            skill_branch_node_ids = self.skill_branch_node_ids

        skills: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.skills, Unset):
            skills = []
            for skills_item_data in self.skills:
                skills_item = skills_item_data.to_dict()
                skills.append(skills_item)

        skills_truncated = self.skills_truncated

        eval_config: dict[str, Any] | None | Unset
        if isinstance(self.eval_config, Unset):
            eval_config = UNSET
        elif isinstance(self.eval_config, EvalConfigSchema):
            eval_config = self.eval_config.to_dict()
        else:
            eval_config = self.eval_config

        graph_recursion_limit: int | None | Unset
        if isinstance(self.graph_recursion_limit, Unset):
            graph_recursion_limit = UNSET
        else:
            graph_recursion_limit = self.graph_recursion_limit

        context_window_strategy: str | Unset = UNSET
        if not isinstance(self.context_window_strategy, Unset):
            context_window_strategy = self.context_window_strategy.value

        agents_catalog_entry_id: int | None | Unset
        if isinstance(self.agents_catalog_entry_id, Unset):
            agents_catalog_entry_id = UNSET
        else:
            agents_catalog_entry_id = self.agents_catalog_entry_id

        impact_metric: dict[str, Any] | None | Unset
        if isinstance(self.impact_metric, Unset):
            impact_metric = UNSET
        elif isinstance(self.impact_metric, ImpactMetricSchema):
            impact_metric = self.impact_metric.to_dict()
        else:
            impact_metric = self.impact_metric

        memory_scope: str | Unset = UNSET
        if not isinstance(self.memory_scope, Unset):
            memory_scope = self.memory_scope.value

        memory_access: str | Unset = UNSET
        if not isinstance(self.memory_access, Unset):
            memory_access = self.memory_access.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "organisation_id": organisation_id,
                "name": name,
                "identifier": identifier,
                "instruction": instruction,
                "is_enabled": is_enabled,
                "can_be_subagent": can_be_subagent,
                "is_bookmarked": is_bookmarked,
                "budget": budget,
                "retry_policy": retry_policy,
                "created_by": created_by,
                "knowledge_base_scope": knowledge_base_scope,
                "metrics": metrics,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if language_model_provider_id is not UNSET:
            field_dict["language_model_provider_id"] = language_model_provider_id
        if model_id is not UNSET:
            field_dict["model_id"] = model_id
        if is_model_valid is not UNSET:
            field_dict["is_model_valid"] = is_model_valid
        if input_schema is not UNSET:
            field_dict["input_schema"] = input_schema
        if output_schema is not UNSET:
            field_dict["output_schema"] = output_schema
        if knowledge_base_node_ids is not UNSET:
            field_dict["knowledge_base_node_ids"] = knowledge_base_node_ids
        if skill_scope is not UNSET:
            field_dict["skill_scope"] = skill_scope
        if skill_branch_node_ids is not UNSET:
            field_dict["skill_branch_node_ids"] = skill_branch_node_ids
        if skills is not UNSET:
            field_dict["skills"] = skills
        if skills_truncated is not UNSET:
            field_dict["skills_truncated"] = skills_truncated
        if eval_config is not UNSET:
            field_dict["eval_config"] = eval_config
        if graph_recursion_limit is not UNSET:
            field_dict["graph_recursion_limit"] = graph_recursion_limit
        if context_window_strategy is not UNSET:
            field_dict["context_window_strategy"] = context_window_strategy
        if agents_catalog_entry_id is not UNSET:
            field_dict["agents_catalog_entry_id"] = agents_catalog_entry_id
        if impact_metric is not UNSET:
            field_dict["impact_metric"] = impact_metric
        if memory_scope is not UNSET:
            field_dict["memory_scope"] = memory_scope
        if memory_access is not UNSET:
            field_dict["memory_access"] = memory_access

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.agent_detail_response_schema_input_schema_type_0 import (
            AgentDetailResponseSchemaInputSchemaType0,  # noqa: PLC0415
        )
        from ..models.agent_detail_response_schema_output_schema_type_0 import (
            AgentDetailResponseSchemaOutputSchemaType0,  # noqa: PLC0415
        )
        from ..models.agent_metrics_schema import AgentMetricsSchema  # noqa: PLC0415
        from ..models.agent_skill_response_schema import AgentSkillResponseSchema  # noqa: PLC0415
        from ..models.budget_schema import BudgetSchema  # noqa: PLC0415
        from ..models.eval_config_schema import EvalConfigSchema  # noqa: PLC0415
        from ..models.impact_metric_schema import ImpactMetricSchema  # noqa: PLC0415
        from ..models.retry_policy_schema import RetryPolicySchema  # noqa: PLC0415

        d = dict(src_dict)
        id = d.pop("id")

        organisation_id = d.pop("organisation_id")

        name = d.pop("name")

        identifier = d.pop("identifier")

        instruction = d.pop("instruction")

        is_enabled = d.pop("is_enabled")

        can_be_subagent = d.pop("can_be_subagent")

        is_bookmarked = d.pop("is_bookmarked")

        budget = BudgetSchema.from_dict(d.pop("budget"))

        retry_policy = RetryPolicySchema.from_dict(d.pop("retry_policy"))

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

        knowledge_base_scope = KnowledgeBaseScope(d.pop("knowledge_base_scope"))

        metrics = AgentMetricsSchema.from_dict(d.pop("metrics"))

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        def _parse_language_model_provider_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        language_model_provider_id = _parse_language_model_provider_id(
            d.pop("language_model_provider_id", UNSET)
        )

        def _parse_model_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        model_id = _parse_model_id(d.pop("model_id", UNSET))

        def _parse_is_model_valid(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_model_valid = _parse_is_model_valid(d.pop("is_model_valid", UNSET))

        def _parse_input_schema(
            data: object,
        ) -> AgentDetailResponseSchemaInputSchemaType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                input_schema_type_0 = (
                    AgentDetailResponseSchemaInputSchemaType0.from_dict(data)
                )

                return input_schema_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AgentDetailResponseSchemaInputSchemaType0 | None | Unset, data)

        input_schema = _parse_input_schema(d.pop("input_schema", UNSET))

        def _parse_output_schema(
            data: object,
        ) -> AgentDetailResponseSchemaOutputSchemaType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                output_schema_type_0 = (
                    AgentDetailResponseSchemaOutputSchemaType0.from_dict(data)
                )

                return output_schema_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AgentDetailResponseSchemaOutputSchemaType0 | None | Unset, data)

        output_schema = _parse_output_schema(d.pop("output_schema", UNSET))

        knowledge_base_node_ids = cast(
            list[int], d.pop("knowledge_base_node_ids", UNSET)
        )

        _skill_scope = d.pop("skill_scope", UNSET)
        skill_scope: SkillScope | Unset
        if isinstance(_skill_scope, Unset):
            skill_scope = UNSET
        else:
            skill_scope = SkillScope(_skill_scope)

        skill_branch_node_ids = cast(list[int], d.pop("skill_branch_node_ids", UNSET))

        _skills = d.pop("skills", UNSET)
        skills: list[AgentSkillResponseSchema] | Unset = UNSET
        if _skills is not UNSET:
            skills = []
            for skills_item_data in _skills:
                skills_item = AgentSkillResponseSchema.from_dict(skills_item_data)

                skills.append(skills_item)

        skills_truncated = d.pop("skills_truncated", UNSET)

        def _parse_eval_config(data: object) -> EvalConfigSchema | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                eval_config_type_0 = EvalConfigSchema.from_dict(data)

                return eval_config_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(EvalConfigSchema | None | Unset, data)

        eval_config = _parse_eval_config(d.pop("eval_config", UNSET))

        def _parse_graph_recursion_limit(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        graph_recursion_limit = _parse_graph_recursion_limit(
            d.pop("graph_recursion_limit", UNSET)
        )

        _context_window_strategy = d.pop("context_window_strategy", UNSET)
        context_window_strategy: ContextWindowStrategy | Unset
        if isinstance(_context_window_strategy, Unset):
            context_window_strategy = UNSET
        else:
            context_window_strategy = ContextWindowStrategy(_context_window_strategy)

        def _parse_agents_catalog_entry_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        agents_catalog_entry_id = _parse_agents_catalog_entry_id(
            d.pop("agents_catalog_entry_id", UNSET)
        )

        def _parse_impact_metric(data: object) -> ImpactMetricSchema | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                impact_metric_type_0 = ImpactMetricSchema.from_dict(data)

                return impact_metric_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ImpactMetricSchema | None | Unset, data)

        impact_metric = _parse_impact_metric(d.pop("impact_metric", UNSET))

        _memory_scope = d.pop("memory_scope", UNSET)
        memory_scope: AgentMemoryScope | Unset
        if isinstance(_memory_scope, Unset):
            memory_scope = UNSET
        else:
            memory_scope = AgentMemoryScope(_memory_scope)

        _memory_access = d.pop("memory_access", UNSET)
        memory_access: AgentMemoryAccess | Unset
        if isinstance(_memory_access, Unset):
            memory_access = UNSET
        else:
            memory_access = AgentMemoryAccess(_memory_access)

        agent_detail_response_schema = cls(
            id=id,
            organisation_id=organisation_id,
            name=name,
            identifier=identifier,
            instruction=instruction,
            is_enabled=is_enabled,
            can_be_subagent=can_be_subagent,
            is_bookmarked=is_bookmarked,
            budget=budget,
            retry_policy=retry_policy,
            created_by=created_by,
            knowledge_base_scope=knowledge_base_scope,
            metrics=metrics,
            description=description,
            language_model_provider_id=language_model_provider_id,
            model_id=model_id,
            is_model_valid=is_model_valid,
            input_schema=input_schema,
            output_schema=output_schema,
            knowledge_base_node_ids=knowledge_base_node_ids,
            skill_scope=skill_scope,
            skill_branch_node_ids=skill_branch_node_ids,
            skills=skills,
            skills_truncated=skills_truncated,
            eval_config=eval_config,
            graph_recursion_limit=graph_recursion_limit,
            context_window_strategy=context_window_strategy,
            agents_catalog_entry_id=agents_catalog_entry_id,
            impact_metric=impact_metric,
            memory_scope=memory_scope,
            memory_access=memory_access,
        )

        agent_detail_response_schema.additional_properties = d
        return agent_detail_response_schema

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
