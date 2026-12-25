---
type: paper
citekey: Su2026-Never
title: "What If Prompt Injection Never Left? Exploring Cross-Session Stored Prompt Injection in Agentic Systems"
authors: ["Liya Su", "Yingjie Zhang", "Suchen Liu", "Yuanbo Xie", "Yulin Li", "Tingwen Liu", "Tianyun Liu"]
year: 2026
venue: "CoRR"
doi: "10.48550/arxiv.2606.04425"
arxiv: "2606.04425"
url: "https://doi.org/10.48550/ARXIV.2606.04425"
source_kind: academic
peer_reviewed_heuristic: false
prisma_route: database_search
prisma_record_no: 1258
prisma_ai_screen: include
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Su et al. 2026.** What If Prompt Injection Never Left? Exploring Cross-Session Stored Prompt Injection in Agentic Systems. CoRR. arXiv:2606.04425. doi:10.48550/arxiv.2606.04425

**PRISMA AI screen (include):** Introduces cross-session stored prompt injection threat and taxonomy for agentic systems.

## Abstract (from the PRISMA record)

Modern agentic systems fundamentally reshape the security boundary of LLMs by introducing persistent system state including memories, filesystems, tools, and other long-lived contextual artifacts that survives across sessions. As external information crosses this boundary and becomes part of persistent agent state, malicious instructions are no longer confined to a single interaction, but can silently persist and influence future executions long after the original attacker interaction has ended. We introduce Cross-Session Stored Prompt Injection, a new threat vector inspired by stored cross-site scripting that redefines prompt injection for agentic systems by extending its threat model across both time, where attacks persist and activate across sessions, and space, where adversarial instructions propagate beyond the immediate prompt into persistent system state. To systematically characterize this emerging threat, we formalize the lifecycle of cross-session stored prompt injection, develop a taxonomy of persistence channels and incorporation mechanisms, and build a sandbox toolkit for evaluation. Our findings suggest that the fundamental challenge of agent security is not merely filtering untrusted inputs, but governing how external information acquires authority as it crosses persistent system boundaries. We hope this work motivates a broader shift from interaction-centric security toward state-centric security, making the secure management of persistent agent state a first-class security principle for the agentic era.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[Cross-boundary access achieved]] | result | demonstrates | We introduce Cross-Session Stored Prompt Injection, a new threat vector inspired by stored cross-site scripting that redefines prompt injection for agentic systems by extending its threat model across both time, where attacks persist and activate across ... |
| [[Persistent foothold established]] | result | demonstrates | We introduce Cross-Session Stored Prompt Injection, a new threat vector inspired by stored cross-site scripting that redefines prompt injection for agentic systems by extending its threat model across both time, where attacks persist and activate across ... |
<!-- literature:end -->

<!-- user-notes -->
## Notes
