from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.agent_memory_access import AgentMemoryAccess
from ..models.agent_memory_scope import AgentMemoryScope
from ..models.context_window_strategy import ContextWindowStrategy
from ..models.knowledge_base_scope import KnowledgeBaseScope
from ..models.skill_scope import SkillScope
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.budget_schema import BudgetSchema
    from ..models.eval_config_schema import EvalConfigSchema
    from ..models.impact_metric_schema import ImpactMetricSchema
    from ..models.retry_policy_schema import RetryPolicySchema
    from ..models.update_agent_payload_schema_input_schema_type_0 import (
        UpdateAgentPayloadSchemaInputSchemaType0,
    )
    from ..models.update_agent_payload_schema_output_schema_type_0 import (
        UpdateAgentPayloadSchemaOutputSchemaType0,
    )


T = TypeVar("T", bound="UpdateAgentPayloadSchema")


@_attrs_define
class UpdateAgentPayloadSchema:
    """Pydantic schema for updating an agent.

    Attributes:
        name (str):
        identifier (str):
        instruction (str):
        is_enabled (bool):
        can_be_subagent (bool):
        budget (BudgetSchema): Agent budget, denominated in credits.

            An uncapped budget is the named scope 'unlimited', never a null budget or a
            negative amount — a cap can only be lifted by saying so. Requests may omit
            the whole budget (it defaults to unlimited), but never `amount` on a
            'limited' budget: a missing cap must not silently become zero credits.
        context_window_strategy (ContextWindowStrategy): How an agent behaves when its conversation approaches the
            model's context window.

            The default is `STOP` (today's behavior): the run simply fails once the
            provider rejects an over-length request. The other two values opt into one
            of LangChain's built-in middlewares that keep a long conversation going —
            `CONTEXT_EDITING` clears old tool results, `SUMMARIZATION` replaces older
            messages with an LLM-generated summary. Callers branch on `is_stop` /
            `is_context_editing` / `is_summarization`, never on comparing the raw value.
        retry_policy (RetryPolicySchema | Unset): How agent execution should behave when a run fails.

            A failure is final by default ('fail'); requests may omit the whole
            policy (it defaults to 'fail'), but never `max_attempts` on a 'retry'
            policy: a missing attempt count must not silently retry forever or not
            at all.
        description (None | str | Unset):
        language_model_provider_id (int | None | Unset):
        model_id (None | str | Unset):
        input_schema (None | Unset | UpdateAgentPayloadSchemaInputSchemaType0): JSON Schema describing the expected
            input structure for this agent.
        output_schema (None | Unset | UpdateAgentPayloadSchemaOutputSchemaType0): JSON Schema describing the expected
            output structure for this agent.
        knowledge_base_scope (KnowledgeBaseScope | Unset): How much of the organisation's knowledge base an agent may
            access.

            The default is `NONE` (no access): access is a deliberate opt-in, so linking
            the knowledge-base tools to an agent never silently grants the whole KB.
            Whole-KB access is a positive, named value (`ALL`) — never the absence of a
            branch — so it can never be granted by a forgotten field. Enforcement branches
            on `is_none` / `is_all` / `is_branch`, never on whether a node id happens to be
            set.
        knowledge_base_node_ids (list[int] | Unset): Folder node ids to confine the agent to. Required (one or more)
            when scope is 'branch'; must be omitted for 'none' or 'all'.
        skill_scope (SkillScope | Unset): Which knowledge-base skills an agent may load at run time.

            The default is `NONE` (no skills): skills are a deliberate opt-in. `ALL`
            and `BRANCH` discover the organisation's published skills (all of them, or
            those under the chosen folders), so a skill published there later becomes
            available without editing the agent. `EXPLICIT` uses exactly the chosen
            skills. Independent of `KnowledgeBaseScope`: reading documents and following
            skills are separate grants. Enforcement branches on the named value, never
            on whether some ids happen to be set.
        skill_node_ids (list[int] | Unset): Knowledge-base skills the agent may use, by node id, when `skill_scope` is
            'explicit'. Each must be a published skill of the organisation; at most 20. When `skill_scope` is omitted, a
            non-empty list means 'explicit' and an empty one 'none'. Send an empty list without a `skill_scope` to detach
            every skill.
        skill_branch_node_ids (list[int] | Unset): Folder node ids whose published skills, at any depth, the agent may
            use. Required (one or more) when `skill_scope` is 'branch'; must be omitted otherwise.
        eval_config (EvalConfigSchema | None | Unset): Metrics this agent is evaluated against, with per-metric
            thresholds and weights.
        graph_recursion_limit (int | None | Unset): Per-agent override for the LangGraph recursion limit (max steps in
            the tool-calling loop). Must not exceed the platform cap (100). If null, LangGraph's own default (25) is used.
        agents_catalog_entry_id (int | None | Unset): Optional reference to the agents catalog entry this agent was
            created from. Used to track catalog template popularity.
        impact_metric (ImpactMetricSchema | None | Unset): The impact (ROI) one run of this agent generates. This is a
            full replacement: omitting the field clears any existing impact metric, it does not leave it unchanged.
        memory_scope (AgentMemoryScope | Unset): How much of the long-term memory system an agent may reach.

            Distinct from `app.domain.agent_memory.value_object.MemoryScopeType`
            (GLOBAL/ORGANISATION/USER), which says whose memory an *entry* belongs
            to. This says how far one agent's own reach extends. `ORGANISATION`
            always includes `USER` - an agent writes only to its own user rung
            (`AgentMemoryStore.default_write_scope`), so an agent that could not
            read that rung back could not recall what it just remembered.
        memory_access (AgentMemoryAccess | Unset): Whether an agent may only recall memory, or also write/forget it.
    """

    name: str
    identifier: str
    instruction: str
    is_enabled: bool
    can_be_subagent: bool
    budget: BudgetSchema
    context_window_strategy: ContextWindowStrategy
    retry_policy: RetryPolicySchema | Unset = UNSET
    description: None | str | Unset = UNSET
    language_model_provider_id: int | None | Unset = UNSET
    model_id: None | str | Unset = UNSET
    input_schema: None | Unset | UpdateAgentPayloadSchemaInputSchemaType0 = UNSET
    output_schema: None | Unset | UpdateAgentPayloadSchemaOutputSchemaType0 = UNSET
    knowledge_base_scope: KnowledgeBaseScope | Unset = UNSET
    knowledge_base_node_ids: list[int] | Unset = UNSET
    skill_scope: SkillScope | Unset = UNSET
    skill_node_ids: list[int] | Unset = UNSET
    skill_branch_node_ids: list[int] | Unset = UNSET
    eval_config: EvalConfigSchema | None | Unset = UNSET
    graph_recursion_limit: int | None | Unset = UNSET
    agents_catalog_entry_id: int | None | Unset = UNSET
    impact_metric: ImpactMetricSchema | None | Unset = UNSET
    memory_scope: AgentMemoryScope | Unset = UNSET
    memory_access: AgentMemoryAccess | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.eval_config_schema import EvalConfigSchema  # noqa: PLC0415
        from ..models.impact_metric_schema import ImpactMetricSchema  # noqa: PLC0415
        from ..models.update_agent_payload_schema_input_schema_type_0 import (
            UpdateAgentPayloadSchemaInputSchemaType0,  # noqa: PLC0415
        )
        from ..models.update_agent_payload_schema_output_schema_type_0 import (
            UpdateAgentPayloadSchemaOutputSchemaType0,  # noqa: PLC0415
        )

        name = self.name

        identifier = self.identifier

        instruction = self.instruction

        is_enabled = self.is_enabled

        can_be_subagent = self.can_be_subagent

        budget = self.budget.to_dict()

        context_window_strategy = self.context_window_strategy.value

        retry_policy: dict[str, Any] | Unset = UNSET
        if not isinstance(self.retry_policy, Unset):
            retry_policy = self.retry_policy.to_dict()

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

        input_schema: dict[str, Any] | None | Unset
        if isinstance(self.input_schema, Unset):
            input_schema = UNSET
        elif isinstance(self.input_schema, UpdateAgentPayloadSchemaInputSchemaType0):
            input_schema = self.input_schema.to_dict()
        else:
            input_schema = self.input_schema

        output_schema: dict[str, Any] | None | Unset
        if isinstance(self.output_schema, Unset):
            output_schema = UNSET
        elif isinstance(self.output_schema, UpdateAgentPayloadSchemaOutputSchemaType0):
            output_schema = self.output_schema.to_dict()
        else:
            output_schema = self.output_schema

        knowledge_base_scope: str | Unset = UNSET
        if not isinstance(self.knowledge_base_scope, Unset):
            knowledge_base_scope = self.knowledge_base_scope.value

        knowledge_base_node_ids: list[int] | Unset = UNSET
        if not isinstance(self.knowledge_base_node_ids, Unset):
            knowledge_base_node_ids = self.knowledge_base_node_ids

        skill_scope: str | Unset = UNSET
        if not isinstance(self.skill_scope, Unset):
            skill_scope = self.skill_scope.value

        skill_node_ids: list[int] | Unset = UNSET
        if not isinstance(self.skill_node_ids, Unset):
            skill_node_ids = self.skill_node_ids

        skill_branch_node_ids: list[int] | Unset = UNSET
        if not isinstance(self.skill_branch_node_ids, Unset):
            skill_branch_node_ids = self.skill_branch_node_ids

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
                "name": name,
                "identifier": identifier,
                "instruction": instruction,
                "is_enabled": is_enabled,
                "can_be_subagent": can_be_subagent,
                "budget": budget,
                "context_window_strategy": context_window_strategy,
            }
        )
        if retry_policy is not UNSET:
            field_dict["retry_policy"] = retry_policy
        if description is not UNSET:
            field_dict["description"] = description
        if language_model_provider_id is not UNSET:
            field_dict["language_model_provider_id"] = language_model_provider_id
        if model_id is not UNSET:
            field_dict["model_id"] = model_id
        if input_schema is not UNSET:
            field_dict["input_schema"] = input_schema
        if output_schema is not UNSET:
            field_dict["output_schema"] = output_schema
        if knowledge_base_scope is not UNSET:
            field_dict["knowledge_base_scope"] = knowledge_base_scope
        if knowledge_base_node_ids is not UNSET:
            field_dict["knowledge_base_node_ids"] = knowledge_base_node_ids
        if skill_scope is not UNSET:
            field_dict["skill_scope"] = skill_scope
        if skill_node_ids is not UNSET:
            field_dict["skill_node_ids"] = skill_node_ids
        if skill_branch_node_ids is not UNSET:
            field_dict["skill_branch_node_ids"] = skill_branch_node_ids
        if eval_config is not UNSET:
            field_dict["eval_config"] = eval_config
        if graph_recursion_limit is not UNSET:
            field_dict["graph_recursion_limit"] = graph_recursion_limit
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
        from ..models.budget_schema import BudgetSchema  # noqa: PLC0415
        from ..models.eval_config_schema import EvalConfigSchema  # noqa: PLC0415
        from ..models.impact_metric_schema import ImpactMetricSchema  # noqa: PLC0415
        from ..models.retry_policy_schema import RetryPolicySchema  # noqa: PLC0415
        from ..models.update_agent_payload_schema_input_schema_type_0 import (
            UpdateAgentPayloadSchemaInputSchemaType0,  # noqa: PLC0415
        )
        from ..models.update_agent_payload_schema_output_schema_type_0 import (
            UpdateAgentPayloadSchemaOutputSchemaType0,  # noqa: PLC0415
        )

        d = dict(src_dict)
        name = d.pop("name")

        identifier = d.pop("identifier")

        instruction = d.pop("instruction")

        is_enabled = d.pop("is_enabled")

        can_be_subagent = d.pop("can_be_subagent")

        budget = BudgetSchema.from_dict(d.pop("budget"))

        context_window_strategy = ContextWindowStrategy(
            d.pop("context_window_strategy")
        )

        _retry_policy = d.pop("retry_policy", UNSET)
        retry_policy: RetryPolicySchema | Unset
        if isinstance(_retry_policy, Unset):
            retry_policy = UNSET
        else:
            retry_policy = RetryPolicySchema.from_dict(_retry_policy)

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

        def _parse_input_schema(
            data: object,
        ) -> None | Unset | UpdateAgentPayloadSchemaInputSchemaType0:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                input_schema_type_0 = (
                    UpdateAgentPayloadSchemaInputSchemaType0.from_dict(data)
                )

                return input_schema_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UpdateAgentPayloadSchemaInputSchemaType0, data)

        input_schema = _parse_input_schema(d.pop("input_schema", UNSET))

        def _parse_output_schema(
            data: object,
        ) -> None | Unset | UpdateAgentPayloadSchemaOutputSchemaType0:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                output_schema_type_0 = (
                    UpdateAgentPayloadSchemaOutputSchemaType0.from_dict(data)
                )

                return output_schema_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UpdateAgentPayloadSchemaOutputSchemaType0, data)

        output_schema = _parse_output_schema(d.pop("output_schema", UNSET))

        _knowledge_base_scope = d.pop("knowledge_base_scope", UNSET)
        knowledge_base_scope: KnowledgeBaseScope | Unset
        if isinstance(_knowledge_base_scope, Unset):
            knowledge_base_scope = UNSET
        else:
            knowledge_base_scope = KnowledgeBaseScope(_knowledge_base_scope)

        knowledge_base_node_ids = cast(
            list[int], d.pop("knowledge_base_node_ids", UNSET)
        )

        _skill_scope = d.pop("skill_scope", UNSET)
        skill_scope: SkillScope | Unset
        if isinstance(_skill_scope, Unset):
            skill_scope = UNSET
        else:
            skill_scope = SkillScope(_skill_scope)

        skill_node_ids = cast(list[int], d.pop("skill_node_ids", UNSET))

        skill_branch_node_ids = cast(list[int], d.pop("skill_branch_node_ids", UNSET))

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

        update_agent_payload_schema = cls(
            name=name,
            identifier=identifier,
            instruction=instruction,
            is_enabled=is_enabled,
            can_be_subagent=can_be_subagent,
            budget=budget,
            context_window_strategy=context_window_strategy,
            retry_policy=retry_policy,
            description=description,
            language_model_provider_id=language_model_provider_id,
            model_id=model_id,
            input_schema=input_schema,
            output_schema=output_schema,
            knowledge_base_scope=knowledge_base_scope,
            knowledge_base_node_ids=knowledge_base_node_ids,
            skill_scope=skill_scope,
            skill_node_ids=skill_node_ids,
            skill_branch_node_ids=skill_branch_node_ids,
            eval_config=eval_config,
            graph_recursion_limit=graph_recursion_limit,
            agents_catalog_entry_id=agents_catalog_entry_id,
            impact_metric=impact_metric,
            memory_scope=memory_scope,
            memory_access=memory_access,
        )

        update_agent_payload_schema.additional_properties = d
        return update_agent_payload_schema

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
