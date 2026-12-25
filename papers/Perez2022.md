---
type: paper
citekey: Perez2022
title: "Ignore Previous Prompt: Attack Techniques For Language Models"
authors: ["Fábio Perez", "Ian Ribeiro"]
year: 2022
venue: "arXiv"
doi: "10.48550/arxiv.2211.09527"
arxiv: "2211.09527"
url: "http://arxiv.org/abs/2211.09527v1"
source_kind: academic
peer_reviewed_heuristic: false
prisma_route: database_search
prisma_record_no: 1961
prisma_ai_screen: include
prisma_human_decision: pending
in_references_bib: true
tags: [paper]
---
<!-- literature:start -->
**Perez and Ribeiro 2022.** Ignore Previous Prompt: Attack Techniques For Language Models. arXiv. arXiv:2211.09527. doi:10.48550/arxiv.2211.09527

**PRISMA AI screen (include):** Foundational paper on goal hijacking and prompt leaking attacks (PromptInject).

## Abstract (from the PRISMA record)

Transformer-based large language models (LLMs) provide a powerful foundation for natural language tasks in large-scale customer-facing applications. However, studies that explore their vulnerabilities emerging from malicious user interaction are scarce. By proposing PromptInject, a prosaic alignment framework for mask-based iterative adversarial prompt composition, we examine how GPT-3, the most widely deployed language model in production, can be easily misaligned by simple handcrafted inputs. In particular, we investigate two types of attacks -- goal hijacking and prompt leaking -- and demonstrate that even low-aptitude, but sufficiently ill-intentioned agents, can easily exploit GPT-3's stochastic nature, creating long-tail risks. The code for PromptInject is available at https://github.com/agencyenterprise/PromptInject.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[Plain text injection]] | attack_type | defines | In particular, we investigate two types of attacks -- goal hijacking and prompt leaking -- and demonstrate that even low-aptitude, but sufficiently ill-intentioned agents, can easily exploit GPT-3's stochastic nature, creating long-tail risks. |
| [[LLM Chat Interface]] | external_connection | defines | — |
| [[Bing Chat Sydney System Prompt Disclosure]] | incident | related | In particular, we investigate two types of attacks -- goal hijacking and prompt leaking -- and demonstrate that even low-aptitude, but sufficiently ill-intentioned agents, can easily exploit GPT-3's stochastic nature, creating long-tail risks. |
| [[Preamble GPT-3 Prompt Injection PoC]] | incident | contemporaneous | In particular, we investigate two types of attacks -- goal hijacking and prompt leaking -- and demonstrate that even low-aptitude, but sufficiently ill-intentioned agents, can easily exploit GPT-3's stochastic nature, creating long-tail risks. |
| [[Simon Willison Prompt Injection Term Coined]] | incident | contemporaneous | In particular, we investigate two types of attacks -- goal hijacking and prompt leaking -- and demonstrate that even low-aptitude, but sufficiently ill-intentioned agents, can easily exploit GPT-3's stochastic nature, creating long-tail risks. |
| [[System prompt disclosed]] | result | defines | In particular, we investigate two types of attacks -- goal hijacking and prompt leaking -- and demonstrate that even low-aptitude, but sufficiently ill-intentioned agents, can easily exploit GPT-3's stochastic nature, creating long-tail risks. |
<!-- literature:end -->

<!-- user-notes -->
## Notes
