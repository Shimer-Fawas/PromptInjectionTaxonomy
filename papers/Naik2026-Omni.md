---
type: paper
citekey: Naik2026-Omni
title: "OMNI-LEAK: Orchestrator Multi-Agent Network Induced Data Leakage"
authors: ["Akshat Naik", "Jay Culligan", "Yarin Gal", "Philip Torr", "Rahaf Aljundi", "Alasdair Paren", "Adel Bibi"]
year: 2026
venue: "arXiv"
doi: "10.48550/arxiv.2602.13477"
arxiv: "2602.13477"
url: "http://arxiv.org/abs/2602.13477v2"
source_kind: academic
peer_reviewed_heuristic: false
prisma_route: database_search
prisma_record_no: 773
prisma_ai_screen: include
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Naik et al. 2026.** OMNI-LEAK: Orchestrator Multi-Agent Network Induced Data Leakage. arXiv. arXiv:2602.13477. doi:10.48550/arxiv.2602.13477

**PRISMA AI screen (include):** Attack leaking data through a single indirect prompt injection in multi-agent systems.

## Abstract (from the PRISMA record)

As Large Language Model (LLM) agents become more capable, their coordinated use in the form of multi-agent systems is anticipated to emerge as a practical paradigm. Prior work has examined the safety and misuse risks associated with agents. However, much of this has focused on the single-agent case and/or setups missing basic engineering safeguards such as access control, revealing a scarcity of threat modeling in multi-agent systems. We investigate the security vulnerabilities of a popular multi-agent pattern known as the orchestrator setup, in which a central agent decomposes and delegates tasks to specialized agents. Through red-teaming a concrete setup representative of a likely future use case, we demonstrate a novel attack vector, OMNI-LEAK, that compromises several agents to leak sensitive data through a single indirect prompt injection, even in the presence of data access control. We report the susceptibility of frontier models to different categories of attacks, finding that both reasoning and non-reasoning models are vulnerable, even when the attacker lacks insider knowledge of the implementation details. Our work highlights the importance of safety research to generalize from single-agent to multi-agent settings, in order to reduce the serious risks of real-world privacy breaches and financial losses and overall public trust in AI agents.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[Agent delegation abuse]] | attack_type | demonstrates | We investigate the security vulnerabilities of a popular multi-agent pattern known as the orchestrator setup, in which a central agent decomposes and delegates tasks to specialized agents. |
| [[Cross-boundary access achieved]] | result | demonstrates | We investigate the security vulnerabilities of a popular multi-agent pattern known as the orchestrator setup, in which a central agent decomposes and delegates tasks to specialized agents. |
<!-- literature:end -->

<!-- user-notes -->
## Notes
