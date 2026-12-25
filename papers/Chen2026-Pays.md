---
type: paper
citekey: Chen2026-Pays
title: "Who Pays the Price? Stakeholder-Centric Prompt Injection Benchmarking for Real-world Web Agents"
authors: ["Kangjie Chen", "Zheyu Liu", "Zihao Wang", "Kar-Wai Fok", "Yutong Wu", "Pin-Yu Chen", "Vrizlynn L. L. Thing", "Dacheng Tao", "Yiming Li", "Tianwei Zhang", "Bo Li"]
year: 2026
venue: "CoRR"
doi: "10.48550/arxiv.2606.13385"
arxiv: "2606.13385"
url: "https://doi.org/10.48550/ARXIV.2606.13385"
source_kind: academic
peer_reviewed_heuristic: false
prisma_route: database_search
prisma_record_no: 1299
prisma_ai_screen: include
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Chen et al. 2026.** Who Pays the Price? Stakeholder-Centric Prompt Injection Benchmarking for Real-world Web Agents. CoRR. arXiv:2606.13385. doi:10.48550/arxiv.2606.13385

**PRISMA AI screen (include):** Benchmark of prompt injection against web agents.

## Abstract (from the PRISMA record)

LLM-based web agents are increasingly deployed in real-world settings such as e-commerce, where they interact extensively with untrusted web content while executing actions that carry direct financial consequences. This makes them vulnerable to prompt-injection attacks, in which seemingly benign web content conceals adversarial instructions that manipulate the agent's behavior. Existing security benchmarks adopt an \textit{attack-centric} perspective, focusing on the technical feasibility of injections while overlooking the nuanced distribution of resulting harms. In practice, however, prompt-injection risk is victim-dependent: a single exploit can produce asymmetric consequences for different stakeholders, and the same attack pattern may exhibit substantially different effectiveness depending on whom it targets. To capture these properties, we introduce StakeBench, a stakeholder-centric benchmark that systematically categorizes and attributes harm in real-world web agent systems for online shopping. In general, StakeBench decomposes prompt-injection risk into 12 concrete attack objectives across three stakeholder classes, realized by 22 reusable templates and instantiated into 264 executable adversarial cases spanning 12 product categories, with each case evaluated along complementary outcome- and process-level metrics. Evaluating four deployable agent-backbone configurations across 3,168 attacked runs, we find substantial and heterogeneous vulnerabilities: no attack objective is reliably resisted by current LLM-based web agents, and outcomes span four qualitatively distinct modes. These patterns are missed by conventional attack-centric, single-metric evaluation, underscoring the need for stakeholder-aware assessment of LLM-based agents in real-world deployments.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[E-Commerce and Retail]] | industry | related | To capture these properties, we introduce StakeBench, a stakeholder-centric benchmark that systematically categorizes and attributes harm in real-world web agent systems for online shopping. |
<!-- literature:end -->

<!-- user-notes -->
## Notes
