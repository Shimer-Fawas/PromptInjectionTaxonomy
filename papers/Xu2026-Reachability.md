---
type: paper
citekey: Xu2026-Reachability
title: "Reachability-Based Capability Confinement for LLM Agents under Indirect Prompt Injection"
authors: ["Lei Xu", "Yang Lu", "Rabimba Karanjai", "Wujie Xiong", "Larry Shi"]
year: 2026
venue: "CoRR"
doi: "10.48550/arxiv.2608.30041"
arxiv: "2608.30041"
url: "https://doi.org/10.48550/ARXIV.2608.30041"
source_kind: academic
peer_reviewed_heuristic: false
prisma_route: database_search
prisma_record_no: 915
prisma_ai_screen: include
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Xu et al. 2026.** Reachability-Based Capability Confinement for LLM Agents under Indirect Prompt Injection. CoRR. arXiv:2608.30041. doi:10.48550/arxiv.2608.30041

**PRISMA AI screen (include):** Capability confinement defense for agents under indirect prompt injection.

## Abstract (from the PRISMA record)

Large language model agents place outputs from external skills into their execution context, allowing attacker-controlled data to influence later privileged actions. Existing defenses mainly classify untrusted content or authorize proposed operations. They do not directly address how an agent's future authority should change once untrusted data enters its state. We present SkillGuard, a harness-level enforcement layer that treats this event as contamination and restricts future capabilities to disconnect the resulting state from deployer-defined forbidden states. Given sound skill summaries and policies, SkillGuard represents security-relevant transitions with a Skill Impact Graph, specifies admissible control over skill parameters via steerability signatures, and mediates invocations with an inline reference monitor. Following contamination, it computes weighted capability restrictions using binary, fractional, or fractional-flow strategies without auxiliary language-model inference. We evaluate SkillGuard on four AgentDojo suites with two backend LLMs, Gemini 2.5 Flash and Llama3.3-70B, against an LLM-only No Defense baseline and three defenses at different system layers: Spotlighting, CaMeL, and AttriGuard. We construct a compositional attack benchmark in which each attack combines observations individually insufficient to induce target violation and evaluate the same baselines on it. Under AgentDojo's Tool Knowledge attacks, SkillGuard eliminates attack success on three of four suites for both backends and reduces it to 4.8% and 14.3% on Slack. Against compositional attacks, it outperforms every baseline on Llama and matches the strongest baseline on Gemini at higher benign utility. Fractional-flow restriction preserves substantially more capabilities than binary restriction at the same attack success rate. Across both settings, SkillGuard adds no model calls or token overhead.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[Information-Flow Control and Policy Enforcement]] | prevention_methodology | proposes-defence | — |
<!-- literature:end -->

<!-- user-notes -->
## Notes
