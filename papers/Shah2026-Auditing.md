---
type: paper
citekey: Shah2026-Auditing
title: "Securing and Auditing Long-Horizon LLM Agents: State-Transfer Auditing and Controls in the Agent Harness"
authors: ["Deep Shah", "Nehal Kathrotia"]
year: 2026
venue: "arXiv"
doi: "10.48550/arxiv.2611.23346"
arxiv: "2611.23346"
url: "http://arxiv.org/abs/2611.23346v1"
source_kind: academic
peer_reviewed_heuristic: false
prisma_route: database_search
prisma_record_no: 1007
prisma_ai_screen: likely_exclude
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Shah and Kathrotia 2026.** Securing and Auditing Long-Horizon LLM Agents: State-Transfer Auditing and Controls in the Agent Harness. arXiv. arXiv:2611.23346. doi:10.48550/arxiv.2611.23346

**PRISMA AI screen (likely_exclude):** Agent harness auditing; indirect injection only one listed failure.

## Abstract (from the PRISMA record)

Long-horizon LLM agents across codebases, web browsers, and enterprise infrastructure rely on an execution harness to move state between the working context, session history, persistent memory, and external environment. While conventional execution traces log model prompts and tool calls, critical security and reliability failures occur during state transfers: a transfer can admit unchecked content (indirect prompt injections, unverified memory writes), rewrite state lossily (context compaction dropping user constraints, memory consolidation stripping source authority), or restore state incompletely (workspace rollbacks leaving aborted KV state active on the inference server). Because current traces omit what crosses these boundaries, failure attribution and runtime monitors fail on multi-step trajectories. We present a state-transfer audit architecture for the agent harness. At each transfer boundary, we define an audit point specifying the minimal hash-chained record the harness emits, separating low-overhead deterministic checks from model-based semantic checks and binding internal context, memory, and inference-server cache state to external actions. We show that the same transfer records required for causal failure attribution supply the durable state needed by runtime security controls, including least-privilege capabilities, replay-resistant authorization outside the prompt, information flow control, obligation monitors, and transactional recovery across multi-agent and infrastructure pipelines. Finally, we analyze multimodal GUI adaptations and implement and evaluate a reference harness middleware across 240 multi-step fault-injection trajectories, showing that transfer records localize root causes and catch cross-transfer violations missed by lifecycle and tool-only logs at microsecond deterministic overhead.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[Memory and Persistence Write Validation]] | prevention_methodology | related | We present a state-transfer audit architecture for the agent harness. |
<!-- literature:end -->

<!-- user-notes -->
## Notes
