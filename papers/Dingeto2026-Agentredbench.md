---
type: paper
citekey: Dingeto2026-Agentredbench
title: "AgentRedBench: Dynamic Redteaming and Integration-Aware Defense for LLM Agents over SaaS Integrations"
authors: ["Hiskias Dingeto", "William Leeney"]
year: 2026
venue: "arXiv"
doi: "10.48550/arxiv.2606.02240"
arxiv: "2606.02240"
url: "http://arxiv.org/abs/2606.02240v3"
source_kind: academic
peer_reviewed_heuristic: false
prisma_route: database_search
prisma_record_no: 121
prisma_ai_screen: include
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Dingeto and Leeney 2026.** AgentRedBench: Dynamic Redteaming and Integration-Aware Defense for LLM Agents over SaaS Integrations. arXiv. arXiv:2606.02240. doi:10.48550/arxiv.2606.02240

**PRISMA AI screen (include):** Benchmark and guard for indirect prompt injection in tool-use agents.

## Abstract (from the PRISMA record)

Indirect prompt injection in tool-use agents is a concrete production threat: LLM agents read from integrations (third-party services such as Gmail, Salesforce, or Jira accessed through tool calls) whose response content the user neither writes nor controls. Existing benchmarks under-measure the threat: most cover only a handful of integrations with the same attack payload replayed across runs, and open-source guards are trained on chat-style data rather than tool-response content. We introduce AGENTREDBENCH, a dynamic LLM-driven redteaming benchmark of 215 subtle underspecified-authorization scenarios across 24 enterprise integrations and five attack types. Across an eight-model panel (Anthropic, OpenAI, Google), no-guard attack success rate ranges from 32% to 81%. To keep the scenario set out of training corpora and preserve headline ASR meaning over time, we release the codebase, integration schemas, and AGENTREDGUARD model openly; the canonical scenarios are evaluated through a maintainer-mediated channel with immutable versioning. AGENTREDGUARD cuts online attack success by 75-77pp across three target model families (Haiku, GPT-5.4-mini, Gemini-3-flash) at 0.0% real-benign false-positive rate (0.2% on a synthetic-benign corpus), outperforming every open-source baseline with non-trivial detection (Llama Guard, PromptGuard 2, ProtectAI) on both axes. Cross-integration and cross-attacker holdouts (two independent attacker families held out from training) confirm the gain transfers beyond the training subset.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[3 Tool-Connected Workflow Agent]] | deployment_context | measures | We introduce AGENTREDBENCH, a dynamic LLM-driven redteaming benchmark of 215 subtle underspecified-authorization scenarios across 24 enterprise integrations and five attack types. |
| [[CRM System]] | external_connection | related | We introduce AGENTREDBENCH, a dynamic LLM-driven redteaming benchmark of 215 subtle underspecified-authorization scenarios across 24 enterprise integrations and five attack types. |
| [[Project Management SaaS]] | external_connection | related | We introduce AGENTREDBENCH, a dynamic LLM-driven redteaming benchmark of 215 subtle underspecified-authorization scenarios across 24 enterprise integrations and five attack types. |
| [[RovoBlast — Atlassian Rovo One-Click URL Parameter Prompt Injection]] | incident | related | We introduce AGENTREDBENCH, a dynamic LLM-driven redteaming benchmark of 215 subtle underspecified-authorization scenarios across 24 enterprise integrations and five attack types. |
| [[Salesforce Agentforce ForcedLeak — CRM Data Exfiltration via Web-to-Lead Injection]] | incident | related | ~ Indirect prompt injection in tool-use agents is a concrete production threat: LLM agents read from integrations (third-party services such as Gmail, Salesforce, or Jira accessed through tool calls) whose response content the user neither writes nor controls. |
| [[Enterprise SaaS and Productivity]] | industry | measures | We introduce AGENTREDBENCH, a dynamic LLM-driven redteaming benchmark of 215 subtle underspecified-authorization scenarios across 24 enterprise integrations and five attack types. |
<!-- literature:end -->

<!-- user-notes -->
## Notes
