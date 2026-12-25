---
type: paper
citekey: Zhang2026-Indirect
title: "Indirect Prompt Injection in the Wild: An Empirical Study of Prevalence, Techniques, and Objectives"
authors: ["Xuenan Zhang", "Bhupendra Acharya", "Giancarlo Pellegrino", "Soheil Khodayari"]
year: 2026
venue: "CoRR"
doi: "10.48550/arxiv.2604.27202"
arxiv: "2604.27202"
url: "https://doi.org/10.48550/ARXIV.2604.27202"
source_kind: academic
peer_reviewed_heuristic: false
prisma_route: database_search
prisma_record_no: 607
prisma_ai_screen: include
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Zhang et al. 2026.** Indirect Prompt Injection in the Wild: An Empirical Study of Prevalence, Techniques, and Objectives. CoRR. arXiv:2604.27202. doi:10.48550/arxiv.2604.27202

**PRISMA AI screen (include):** Large-scale empirical study of indirect prompt injections in the wild.

## Abstract (from the PRISMA record)

As LLMs are increasingly integrated into systems that browse, retrieve, summarize, and act on web content, webpages have become an untrusted input vector for downstream model behavior. This enables site owners, contributors, and adversaries to embed instructions directly in web resources, i.e., indirect prompt injections. While prior work demonstrates such attacks in controlled settings, their prevalence, deployment, and real-world impact remain unclear. We present one of the first large-scale empirical analyses of indirect prompt injections in webpages and HTTP responses. Analyzing 1.2B URLs from 24.8M hosts, we identify 15.3K validated instances across 11.7K pages. These are not isolated cases: a small number of recurring templates account for most cases. We characterize their objectives, delivery mechanisms, visibility, persistence, and impact, revealing a heterogeneous ecosystem spanning disruptive prompts, reputation manipulation, content-protection directives, and AI-bot detection, targeting systems such as crawlers, search pipelines, customer-support agents, and hiring workflows. A key finding is that most instructions target machines rather than humans: about 70% appear in non-rendered HTML (e.g., headers, comments, metadata), and many visible cases are hidden via rendering techniques. To assess practical risk, we run 5,200 controlled experiments across 13 models and four webpage representations. Our results show compliance is limited but non-negligible, reaching up to 8% for smaller models on plain-text inputs, while structured representations reduce compliance by preserving structural cues. Overall, prompt-based interference is already present in the web ecosystem and represents a growing source of tension between LLM-driven automation and the sites it consumes.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[Google Security Blog — Indirect Prompt Injection Prevalence Study 2026]] | incident | corroborates | ~ While prior work demonstrates such attacks in controlled settings, their prevalence, deployment, and real-world impact remain unclear. |
| [[Unit 42 — Indirect Prompt Injection in the Wild — Full Telemetry Report]] | incident | corroborates | ~ While prior work demonstrates such attacks in controlled settings, their prevalence, deployment, and real-world impact remain unclear. |
| [[Zscaler ThreatLabz — In-the-Wild Indirect Injection Driving AI Agent Crypto Payments]] | incident | corroborates | ~ While prior work demonstrates such attacks in controlled settings, their prevalence, deployment, and real-world impact remain unclear. |
<!-- literature:end -->

<!-- user-notes -->
## Notes
