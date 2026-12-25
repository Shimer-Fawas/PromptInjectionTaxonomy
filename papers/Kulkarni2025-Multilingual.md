---
type: paper
citekey: Kulkarni2025-Multilingual
title: "Multilingual Hidden Prompt Injection Attacks on LLM-Based Academic Reviewing"
authors: ["Ajinkya Kulkarni", "Mathew Magimai-Doss", "Panagiotis Theocharopoulos"]
year: 2025
venue: "CoRR"
doi: "10.48550/arxiv.2512.23684"
arxiv: "2512.23684"
url: "https://doi.org/10.48550/ARXIV.2512.23684"
source_kind: academic
peer_reviewed_heuristic: false
prisma_route: database_search
prisma_record_no: 1587
prisma_ai_screen: include
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Kulkarni et al. 2025.** Multilingual Hidden Prompt Injection Attacks on LLM-Based Academic Reviewing. CoRR. arXiv:2512.23684. doi:10.48550/arxiv.2512.23684

**PRISMA AI screen (include):** Evaluates hidden prompt injection attacks on LLM peer review across languages.

## Abstract (from the PRISMA record)

Large language models (LLMs) are increasingly considered for use in high-impact workflows, including academic peer review. However, LLMs are vulnerable to document-level hidden prompt injection attacks. In this work, we construct a dataset of approximately 500 real academic papers accepted to ICML and evaluate the effect of embedding hidden adversarial prompts within these documents. Each paper is injected with semantically equivalent instructions in four different languages and reviewed using an LLM. We find that prompt injection induces substantial changes in review scores and accept/reject decisions for English, Japanese, and Chinese injections, while Arabic injections produce little to no effect. These results highlight the susceptibility of LLM-based reviewing systems to document-level prompt injection and reveal notable differences in vulnerability across languages.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[Language switching]] | attack_type | demonstrates | ~ Large language models (LLMs) are increasingly considered for use in high-impact workflows, including academic peer review. |
<!-- literature:end -->

<!-- user-notes -->
## Notes
