---
type: paper
citekey: Pak2026-Automatic
title: "Defending Against Prompt Injection Attacks Using Automatic System Prompt Engineering"
authors: ["Wooguil Pak", "Hyeokjin Kwon"]
year: 2026
venue: "ICAIIC"
doi: "10.1109/icaiic68212.2026.11454261"
arxiv: ""
url: "https://doi.org/10.1109/ICAIIC68212.2026.11454261"
source_kind: academic
peer_reviewed_heuristic: true
prisma_route: database_search
prisma_record_no: 384
prisma_ai_screen: include
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Pak and Kwon 2026.** Defending Against Prompt Injection Attacks Using Automatic System Prompt Engineering. ICAIIC. doi:10.1109/icaiic68212.2026.11454261

**PRISMA AI screen (include):** Defense against prompt injection via automatic system prompt optimization.

## Abstract (from the PRISMA record)

Large language models are vulnerable to jailbreak and prompt injection attacks, and most existing defenses rely on a single, human-crafted global system prompt. This paper proposes a method that automatically optimizes only the suffix of the system prompt on a per-cluster basis while keeping the model parameters and the global prefix fixed. We cluster attack prompts using k-means on the model's final hidden states, and, for each cluster, learn a suffix through an Analyzer-Rebuilder loop. In evaluations that combine an LLM judge with watermark-based detection, our method reduces the test attack success rate (ASR) from about 0.42 to$\text{0. 2 8}$.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[System Prompt and Instruction Hardening]] | prevention_methodology | proposes-defence | This paper proposes a method that automatically optimizes only the suffix of the system prompt on a per-cluster basis while keeping the model parameters and the global prefix fixed. |
<!-- literature:end -->

<!-- user-notes -->
## Notes
