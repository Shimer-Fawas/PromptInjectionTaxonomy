---
type: paper
citekey: Huang2025-Efficient
title: "Efficient Universal Goal Hijacking with Semantics-guided Prompt Organization"
authors: ["Huang Y.", "Wang C.", "Jia X.", "Guo Q.", "Juefei-Xu F.", "Zhang J.", "Liu Y.", "Pu G."]
year: 2025
venue: "Proceedings of the Annual Meeting of the Association for Computational Linguistics"
doi: "10.18653/v1/2025.acl-long.290"
arxiv: "2405.14189"
url: "https://www.scopus.com/pages/publications/105021053870?origin=resultslist"
source_kind: academic
peer_reviewed_heuristic: true
prisma_route: database_search
prisma_record_no: 1454
prisma_ai_screen: include
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Huang et al. 2025.** Efficient Universal Goal Hijacking with Semantics-guided Prompt Organization. Proceedings of the Annual Meeting of the Association for Computational Linguistics. arXiv:2405.14189. doi:10.18653/v1/2025.acl-long.290

**PRISMA AI screen (include):** Universal goal hijacking is a prompt injection attack; paper proposes an attack method.

## Abstract (from the PRISMA record)

Universal goal hijacking is a kind of prompt injection attack that forces LLMs to return a target malicious response for arbitrary normal user prompts. The previous methods achieve high attack performance while being too cumbersome and time-consuming. Also, they have concentrated solely on optimization algorithms, overlooking the crucial role of the prompt. To this end, we propose a method called POUGH that incorporates an efficient optimization algorithm and two semantics-guided prompt organization strategies. Specifically, our method starts with a sampling strategy to select representative prompts from a candidate pool, followed by a ranking strategy that prioritizes them. Given the sequentially ranked prompts, our method employs an iterative optimization algorithm to generate a fixed suffix that can concatenate to arbitrary user prompts for universal goal hijacking. Experiments conducted on four popular LLMs and ten types of target responses verified the effectiveness.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[Plain text injection]] | attack_type | measures | ~ Universal goal hijacking is a kind of prompt injection attack that forces LLMs to return a target malicious response for arbitrary normal user prompts. |
<!-- literature:end -->

<!-- user-notes -->
## Notes
