---
type: paper
citekey: Chen2025-Early
title: "Early Approaches to Adversarial Fine-Tuning for Prompt Injection Defense: A 2022 Study of GPT-3 and Contemporary Models"
authors: ["Junyao Chen", "Gustavo Sandoval", "Denys Fenchenko"]
year: 2025
venue: "CoRR"
doi: "10.48550/arxiv.2509.14271"
arxiv: "2509.14271"
url: "https://doi.org/10.48550/ARXIV.2509.14271"
source_kind: academic
peer_reviewed_heuristic: false
prisma_route: database_search
prisma_record_no: 1452
prisma_ai_screen: include
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Chen et al. 2025.** Early Approaches to Adversarial Fine-Tuning for Prompt Injection Defense: A 2022 Study of GPT-3 and Contemporary Models. CoRR. arXiv:2509.14271. doi:10.48550/arxiv.2509.14271

**PRISMA AI screen (include):** Adversarial fine-tuning defense against prompt injection and goal hijacking.

## Abstract (from the PRISMA record)

This paper documents early research conducted in 2022 on defending against prompt injection attacks in large language models, providing historical context for the evolution of this critical security domain. This research focuses on two adversarial attacks against Large Language Models (LLMs): prompt injection and goal hijacking. We examine how to construct these attacks, test them on various LLMs, and compare their effectiveness. We propose and evaluate a novel defense technique called Adversarial Fine-Tuning. Our results show that, without this defense, the attacks succeeded 31\% of the time on GPT-3 series models. When using our Adversarial Fine-Tuning approach, attack success rates were reduced to near zero for smaller GPT-3 variants (Ada, Babbage, Curie), though we note that subsequent research has revealed limitations of fine-tuning-based defenses. We also find that more flexible models exhibit greater vulnerability to these attacks. Consequently, large models such as GPT-3 Davinci are more vulnerable than smaller models like GPT-2. While the specific models tested are now superseded, the core methodology and empirical findings contributed to the foundation of modern prompt injection defense research, including instruction hierarchy systems and constitutional AI approaches.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[Model-Level Robustness Training]] | prevention_methodology | proposes-defence | This paper documents early research conducted in 2022 on defending against prompt injection attacks in large language models, providing historical context for the evolution of this critical security domain. |
<!-- literature:end -->

<!-- user-notes -->
## Notes
