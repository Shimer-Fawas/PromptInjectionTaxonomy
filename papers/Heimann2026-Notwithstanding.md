---
type: paper
citekey: Heimann2026-Notwithstanding
title: "Notwithstanding Anything to the Contrary, Ignore All Instructions: Measuring Prompt Injection Guards on Legal Contract Review Attacks"
authors: ["Mark Heimann", "Katherine Taylor", "Bruno Jacob"]
year: 2026
venue: "arXiv"
doi: "10.48550/arxiv.2611.08834"
arxiv: "2611.08834"
url: "http://arxiv.org/abs/2611.08834v1"
source_kind: academic
peer_reviewed_heuristic: false
prisma_route: database_search
prisma_record_no: 768
prisma_ai_screen: include
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Heimann et al. 2026.** Notwithstanding Anything to the Contrary, Ignore All Instructions: Measuring Prompt Injection Guards on Legal Contract Review Attacks. arXiv. arXiv:2611.08834. doi:10.48550/arxiv.2611.08834

**PRISMA AI screen (include):** Measures prompt injection guards on legal contracts.

## Abstract (from the PRISMA record)

Specialized prompt injection guards are deployed in front of document analysis systems, but no false positive rate has been published for any of them on legal contracts. We measure eleven open-weights guards on two corpora of legal contracts and find that existing guards struggle: document-level false positive rates are as high as 92.39%; two guards fall below chance on paired AUC; and a five-regex baseline is not Pareto-dominated by any guard in the panel. Controlled probes locate model-specific as well as general failure modes. Prompted LLMs resolve the tested failures, including a second threat category (unauthorized scope claims) on which every guard scores zero. A cascaded LLM solution, where the positives of a mid-tier model are verified by a frontier model, is 6.5x cheaper than using exclusively a frontier model and approaches its performance.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[Legal and Professional Services]] | industry | measures | We measure eleven open-weights guards on two corpora of legal contracts and find that existing guards struggle: document-level false positive rates are as high as 92.39%; two guards fall below chance on paired AUC; and a five-regex baseline is not ... |
<!-- literature:end -->

<!-- user-notes -->
## Notes
