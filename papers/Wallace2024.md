---
type: paper
citekey: Wallace2024
title: "The Instruction Hierarchy: Training LLMs to Prioritize Privileged Instructions"
authors: ["Eric Wallace", "Kai Xiao", "Reimar Leike", "Lilian Weng", "Johannes Heidecke", "Alex Beutel"]
year: 2024
venue: "arXiv"
doi: "10.48550/arxiv.2404.13208"
arxiv: "2404.13208"
url: "http://arxiv.org/abs/2404.13208v1"
source_kind: academic
peer_reviewed_heuristic: false
prisma_route: database_search
prisma_record_no: 1922
prisma_ai_screen: include
prisma_human_decision: pending
in_references_bib: true
tags: [paper]
---
<!-- literature:start -->
**Wallace et al. 2024.** The Instruction Hierarchy: Training LLMs to Prioritize Privileged Instructions. arXiv. arXiv:2404.13208. doi:10.48550/arxiv.2404.13208

**PRISMA AI screen (include):** Proposes instruction hierarchy to defend LLMs against prompt injections.

## Abstract (from the PRISMA record)

Today's LLMs are susceptible to prompt injections, jailbreaks, and other attacks that allow adversaries to overwrite a model's original instructions with their own malicious prompts. In this work, we argue that one of the primary vulnerabilities underlying these attacks is that LLMs often consider system prompts (e.g., text from an application developer) to be the same priority as text from untrusted users and third parties. To address this, we propose an instruction hierarchy that explicitly defines how models should behave when instructions of different priorities conflict. We then propose a data generation method to demonstrate this hierarchical instruction following behavior, which teaches LLMs to selectively ignore lower-privileged instructions. We apply this method to GPT-3.5, showing that it drastically increases robustness -- even for attack types not seen during training -- while imposing minimal degradations on standard capabilities.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[Model-Level Robustness Training]] | prevention_methodology | proposes-defence | ~ Today's LLMs are susceptible to prompt injections, jailbreaks, and other attacks that allow adversaries to overwrite a model's original instructions with their own malicious prompts. |
| [[System Prompt and Instruction Hardening]] | prevention_methodology | proposes-defence | To address this, we propose an instruction hierarchy that explicitly defines how models should behave when instructions of different priorities conflict. |
<!-- literature:end -->

<!-- user-notes -->
## Notes
