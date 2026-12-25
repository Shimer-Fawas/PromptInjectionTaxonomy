---
type: paper
citekey: Fogel2026-Inference
title: "Inference-Time Backdoors via Chat Templates: From LLM Supply Chains to Agentic System Compromise"
authors: ["Ariel Fogel", "Omer Hofman", "Eilon Cohen", "Roman Vainshtein"]
year: 2026
venue: "arXiv"
doi: "10.48550/arxiv.2602.04653"
arxiv: "2602.04653"
url: "http://arxiv.org/abs/2602.04653v4"
source_kind: academic
peer_reviewed_heuristic: false
prisma_route: database_search
prisma_record_no: 608
prisma_ai_screen: needs_human
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Fogel et al. 2026.** Inference-Time Backdoors via Chat Templates: From LLM Supply Chains to Agentic System Compromise. arXiv. arXiv:2602.04653. doi:10.48550/arxiv.2602.04653

**PRISMA AI screen (needs_human):** Template-based inference-time backdoor that hijacks tool use and bypasses injection defenses; relation to PI borderline.

## Abstract (from the PRISMA record)

Open-weight language models are increasingly used in production settings, raising new security challenges. One prominent threat is backdoor attacks, in which adversaries embed hidden behaviors that activate under specific conditions. Previous work has assumed that adversaries have access to training pipelines or deployment infrastructure. We propose a novel attack surface requiring neither: the "chat template". Chat templates are executable programs invoked at every inference call, often implemented in Jinja2, that occupy a privileged position between user input and model processing. We show that an adversary who distributes a model with a maliciously modified template can implant an inference-time backdoor without modifying model weights, poisoning training data, or controlling runtime infrastructure. We evaluate this attack across three deployment tiers. At the LLM level, triggered backdoors reduce factual accuracy from 90% to 15% on average and induce attacker-controlled URL emission with success rates exceeding 80%, while benign inputs show no measurable degradation; these results hold across eighteen models. At the agent level, template backdoors hijack tool-use across two benchmarks spanning 3,868 episodes, bypassing every tested injection defense offered by the benchmarks while remaining fully dormant absent the trigger. At the multi-agent system level, we demonstrate how a single poisoned artifact compromises a real-world agentic deployment and propagates supply-chain code poisoning downstream. The poisoned artifacts evade all security scans on the largest open model distribution platform; and because the payload is rendered by the template before user input is processed, it is architecturally unreachable by input-level defenses such as prompt injection guardrails. These results establish chat templates as a reliable and undefended attack in the open-weight AI supply chain.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[Markup and structure exploitation]] | attack_type | demonstrates | We propose a novel attack surface requiring neither: the "chat template". |
<!-- literature:end -->

<!-- user-notes -->
## Notes
