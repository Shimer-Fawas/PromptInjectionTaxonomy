---
type: paper
citekey: Paul2026-Single
title: "Beyond Single-Model Injection: A Threat Model and Defense Architecture for Prompt Injection in Multi-Agent Systems"
authors: ["Rudrendu Kumar Paul", "Sourav Nandy"]
year: 2026
venue: "CoRR"
doi: "10.48550/arxiv.2609.22949"
arxiv: "2609.22949"
url: "https://doi.org/10.48550/ARXIV.2609.22949"
source_kind: academic
peer_reviewed_heuristic: false
prisma_route: database_search
prisma_record_no: 249
prisma_ai_screen: include
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Paul and Nandy 2026.** Beyond Single-Model Injection: A Threat Model and Defense Architecture for Prompt Injection in Multi-Agent Systems. CoRR. arXiv:2609.22949. doi:10.48550/arxiv.2609.22949

**PRISMA AI screen (include):** Threat model and defenses for prompt injection in multi-agent systems.

## Abstract (from the PRISMA record)

Existing prompt injection research focuses on single-model chatbot scenarios, where an attacker manipulates one LLM through crafted input. Multi-agent systems amplify this threat through three mechanisms absent from single-model settings: inter-agent message passing creates injection channels invisible to perimeter defenses, shared tool access enables privilege escalation across agent boundaries, and trust propagation allows a compromised agent to influence upstream orchestrators. We construct a threat model enumerating 14 attack vectors across four categories: direct injection via user input (3 vectors), indirect injection via tool outputs (4 vectors), inter-agent injection via message passing (4 vectors), and cascading injection through orchestrator manipulation (3 vectors). Testing all 14 vectors against a 6-agent production-representative system, we find that 67% of agents are vulnerable to at least one scope violation even with system-prompt-level guardrails, and indirect injection via tool outputs succeeds in 43% of attempts. Four architectural defenses reduce overall injection success from 31.2% to 4.2%: message signing with provenance tracking (inter-agent injection down 91%), input/output sanitization at agent boundaries (indirect injection down 78%), privilege-scoped tool access per agent role (privilege escalation eliminated entirely), and anomaly detection on inter-agent communication patterns (84% of cascading attempts caught).

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[Agent-to-Agent Protocol]] | external_connection | surveys | Testing all 14 vectors against a 6-agent production-representative system, we find that 67% of agents are vulnerable to at least one scope violation even with system-prompt-level guardrails, and indirect injection via tool outputs succeeds in 43% of attempts. |
<!-- literature:end -->

<!-- user-notes -->
## Notes
