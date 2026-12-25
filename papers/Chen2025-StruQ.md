---
type: paper
citekey: Chen2025-StruQ
title: "StruQ: Defending Against Prompt Injection with Structured Queries"
authors: ["Chen S.", "Piet J.", "Sitawarin C.", "Wagner D."]
year: 2025
venue: "Proceedings of the 34th USENIX Security Symposium"
doi: "10.48550/arxiv.2402.06363"
arxiv: "2402.06363"
url: "https://www.scopus.com/pages/publications/105021340158?origin=resultslist"
source_kind: academic
peer_reviewed_heuristic: true
prisma_route: database_search
prisma_record_no: 1727
prisma_ai_screen: include
prisma_human_decision: pending
in_references_bib: true
tags: [paper]
---
<!-- literature:start -->
**Chen et al. 2025.** StruQ: Defending Against Prompt Injection with Structured Queries. Proceedings of the 34th USENIX Security Symposium. arXiv:2402.06363. doi:10.48550/arxiv.2402.06363

**PRISMA AI screen (include):** Proposes a defense against prompt injection via structured queries.

## Abstract (from the PRISMA record)

Recent advances in Large Language Models (LLMs) enable exciting LLM-integrated applications, which perform text-based tasks by utilizing their advanced language understanding capabilities. However, as LLMs have improved, so have the attacks against them. Prompt injection attacks are an important threat: they trick the model into deviating from the original application's instructions and instead follow user directives. These attacks rely on the LLM's ability to follow instructions and inability to separate prompts and user data. We introduce structured queries, a general approach to tackle this problem. Structured queries separate prompts and data into two channels. We implement a system that supports structured queries. This system is made of (1) a secure front-end that formats a prompt and user data into a special format, and (2) a specially trained LLM that can produce high-quality outputs from these inputs. The LLM is trained using a novel fine-tuning strategy: we convert a base (non-instruction-tuned) LLM to a structured instruction-tuned model that will only follow instructions in the prompt portion of a query. To do so, we augment standard instruction tuning datasets with examples that also include instructions in the data portion of the query, and fine-tune the model to ignore these. Our system significantly improves resistance to prompt injection attacks, with little or no impact on utility. Our code is released at https://github.com/Sizhe-Chen/StruQ.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[Model-Level Robustness Training]] | prevention_methodology | proposes-defence | ~ Prompt injection attacks are an important threat: they trick the model into deviating from the original application's instructions and instead follow user directives. |
| [[Structured Query and Command Validation]] | prevention_methodology | proposes-defence | We introduce structured queries, a general approach to tackle this problem. |
| [[Trusted-Untrusted Content Separation]] | prevention_methodology | proposes-defence | We introduce structured queries, a general approach to tackle this problem. |
<!-- literature:end -->

<!-- user-notes -->
## Notes
