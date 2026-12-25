---
type: paper
citekey: Murray2025-Phantomlint
title: "PhantomLint: Principled Detection of Hidden LLM Prompts in Structured Documents"
authors: ["Toby Murray"]
year: 2025
venue: "arXiv"
doi: "10.48550/arxiv.2508.17884"
arxiv: "2508.17884"
url: "http://arxiv.org/abs/2508.17884v2"
source_kind: academic
peer_reviewed_heuristic: false
prisma_route: database_search
prisma_record_no: 1598
prisma_ai_screen: include
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Murray 2025.** PhantomLint: Principled Detection of Hidden LLM Prompts in Structured Documents. arXiv. arXiv:2508.17884. doi:10.48550/arxiv.2508.17884

**PRISMA AI screen (include):** Detects hidden LLM prompts in documents used for indirect prompt injection.

## Abstract (from the PRISMA record)

Hidden LLM prompts have appeared in online documents with increasing frequency. Their goal is to trigger indirect prompt injection attacks while remaining undetected from human oversight, to manipulate LLM-powered automated document processing systems, against applications as diverse as résumé screeners through to academic peer review processes. Detecting hidden LLM prompts is therefore important for ensuring trust in AI-assisted human decision making. This paper presents the first principled approach to hidden LLM prompt detection in structured documents. We implement our approach in a prototype tool called PhantomLint. We evaluate PhantomLint against a corpus of 3,402 documents, including both PDF and HTML documents, and covering academic paper preprints, CVs, theses and more. We find that our approach is generally applicable against a wide range of methods for hiding LLM prompts from visual inspection, has a very low false positive rate (approx. 0.092%), is practically useful for detecting hidden LLM prompts in real documents, while achieving acceptable performance.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[Notion AI Data Exfiltration via Invisible PDF Prompt Injection]] | incident | related | This paper presents the first principled approach to hidden LLM prompt detection in structured documents. |
<!-- literature:end -->

<!-- user-notes -->
## Notes
