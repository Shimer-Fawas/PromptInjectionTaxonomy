---
type: paper
citekey: Ma2025-Browsesafe
title: "BrowseSafe: Understanding and Preventing Prompt Injection Within AI Browser Agents"
authors: ["Jerry Ma", "Kaiyuan Zhang", "Denis Yarats", "Mark Tenenholtz", "Kyle Polley", "Ninghui Li"]
year: 2025
venue: "CoRR"
doi: "10.48550/arxiv.2511.20597"
arxiv: "2511.20597"
url: "https://doi.org/10.48550/ARXIV.2511.20597"
source_kind: academic
peer_reviewed_heuristic: false
prisma_route: database_search
prisma_record_no: 1395
prisma_ai_screen: include
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Ma et al. 2025.** BrowseSafe: Understanding and Preventing Prompt Injection Within AI Browser Agents. CoRR. arXiv:2511.20597. doi:10.48550/arxiv.2511.20597

**PRISMA AI screen (include):** Benchmarks and defends against prompt injection in browser agents.

## Abstract (from the PRISMA record)

The integration of artificial intelligence (AI) agents into web browsers introduces security challenges that go beyond traditional web application threat models. Prior work has identified prompt injection as a new attack vector for web agents, yet the resulting impact within real-world environments remains insufficiently understood. In this work, we examine the landscape of prompt injection attacks and synthesize a benchmark of attacks embedded in realistic HTML payloads. Our benchmark goes beyond prior work by emphasizing injections that can influence real-world actions rather than mere text outputs, and by presenting attack payloads with complexity and distractor frequency similar to what real-world agents encounter. We leverage this benchmark to conduct a comprehensive empirical evaluation of existing defenses, assessing their effectiveness across a suite of frontier AI models. We propose a multi-layered defense strategy comprising both architectural and model-based defenses to protect against evolving prompt injection attacks. Our work offers a blueprint for designing practical, secure web agents through a defense-in-depth approach.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[Perplexity BrowseSafe Classifier Bypass — 36% Prompt Injection Pass Rate via Encoding Attacks]] | incident | related | In this work, we examine the landscape of prompt injection attacks and synthesize a benchmark of attacks embedded in realistic HTML payloads. |
<!-- literature:end -->

<!-- user-notes -->
## Notes
