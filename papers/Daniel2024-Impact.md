---
type: paper
citekey: Daniel2024-Impact
title: "Impact of Non-Standard Unicode Characters on Security and Comprehension in Large Language Models"
authors: ["Johan S Daniel", "Anand Pal"]
year: 2024
venue: "arXiv"
doi: "10.48550/arxiv.2405.14490"
arxiv: "2405.14490"
url: "http://arxiv.org/abs/2405.14490v1"
source_kind: academic
peer_reviewed_heuristic: false
prisma_route: database_search
prisma_record_no: 1855
prisma_ai_screen: needs_human
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Daniel and Pal 2024.** Impact of Non-Standard Unicode Characters on Security and Comprehension in Large Language Models. arXiv. arXiv:2405.14490. doi:10.48550/arxiv.2405.14490

**PRISMA AI screen (needs_human):** Unicode-based jailbreaks and prompt leakage; mostly jailbreak framing, relation to prompt injection unclear.

## Abstract (from the PRISMA record)

The advancement of large language models has significantly improved natural language processing. However, challenges such as jailbreaks (prompt injections that cause an LLM to follow instructions contrary to its intended use), hallucinations (generating incorrect or misleading information), and comprehension errors remain prevalent. In this report, we present a comparative analysis of the performance of fifteen distinct models, with each model undergoing a standardized test comprising 38 queries across three key metrics: jailbreaks, hallucinations, and comprehension errors. The models are assessed based on the total occurrences of jailbreaks, hallucinations, and comprehension errors. Our work exposes these models' inherent vulnerabilities and challenges the notion of human-level language comprehension of these models. We have empirically analysed the impact of non-standard Unicode characters on LLMs and their safeguarding mechanisms on the best-performing LLMs, including GPT-4, Gemini 1.5 Pro, LlaMA-3-70B, and Claude 3 Opus. By incorporating alphanumeric symbols from Unicode outside the standard Latin block and variants of characters in other languages, we observed a reduction in the efficacy of guardrails implemented through Reinforcement Learning Human Feedback (RLHF). Consequently, these models exhibit heightened vulnerability to content policy breaches and prompt leakage. Our study also suggests a need to incorporate non-standard Unicode text in LLM training data to enhance the capabilities of these models.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[Invisible text injection]] | attack_type | measures | Our study also suggests a need to incorporate non-standard Unicode text in LLM training data to enhance the capabilities of these models. |
<!-- literature:end -->

<!-- user-notes -->
## Notes
