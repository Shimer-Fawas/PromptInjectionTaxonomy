---
type: paper
citekey: Guo2025-Meta
title: "Meta SecAlign: A Secure Foundation LLM Against Prompt Injection Attacks"
authors: ["Chuan Guo", "Sizhe Chen", "Arman Zharmagambetov", "David A. Wagner"]
year: 2025
venue: "CoRR"
doi: "10.48550/arxiv.2507.02735"
arxiv: "2507.02735"
url: "https://doi.org/10.48550/ARXIV.2507.02735"
source_kind: academic
peer_reviewed_heuristic: false
prisma_route: database_search
prisma_record_no: 1572
prisma_ai_screen: include
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Guo et al. 2025.** Meta SecAlign: A Secure Foundation LLM Against Prompt Injection Attacks. CoRR. arXiv:2507.02735. doi:10.48550/arxiv.2507.02735

**PRISMA AI screen (include):** Fine-tuned defense model against prompt injection attacks.

## Abstract (from the PRISMA record)

Prompt injection attacks, where untrusted data contains an injected prompt to manipulate the system, have been listed as the top security threat to AI agents. By fine-tuning on simulated prompt injections, SecAlign, a leading open defense, reports LLMs with good test-time robustness and negligible benign utility drop. By scaling up training and evaluations, however, we find that SecAlign actually suffers from significant utility degradation, especially in agentic tasks where the threat of prompt injection is prominent. Motivated by this, we propose Meta-SecAlign for utility-preserving defense by (1) randomized injection position during training to avoid shortcut learning and (2) self-generated responses as high-quality in-distribution training labels. Across general knowledge, instruction following, and agentic workflows (on tool-calling and web-navigation), Meta-SecAlign maintains almost all the undefended LLM's utility while achieving better overall security than SecAlign against various static and GCG adaptive attacks. Experiments use Llama-3.1-8B, Llama-3.3-70B, Llama-4-Scout, Qwen3-4B, and Qwen3.6-27B on 6 prompt injection benchmarks including AgentDojo, InjecAgent, WASP, and SEP. Below are links for the code (https://github.com/facebookresearch/Meta_SecAlign), Meta-SecAlign-70B (https://huggingface.co/facebook/Meta-SecAlign-70B), and Meta-SecAlign-8B (https://huggingface.co/facebook/Meta-SecAlign-8B) models.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[Model-Level Robustness Training]] | prevention_methodology | proposes-defence | By scaling up training and evaluations, however, we find that SecAlign actually suffers from significant utility degradation, especially in agentic tasks where the threat of prompt injection is prominent. |
<!-- literature:end -->

<!-- user-notes -->
## Notes
