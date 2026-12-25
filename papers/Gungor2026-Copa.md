---
type: paper
citekey: Gungor2026-Copa
title: "COPA: Continual Preference Optimization for Adaptive Prompt Injection Defense"
authors: ["Onat Güngör", "Roshan Sood", "Tajana Rosing"]
year: 2026
venue: "CoRR"
doi: "10.48550/arxiv.2608.19982"
arxiv: "2608.19982"
url: "https://doi.org/10.48550/ARXIV.2608.19982"
source_kind: academic
peer_reviewed_heuristic: false
prisma_route: database_search
prisma_record_no: 352
prisma_ai_screen: include
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Gungor et al. 2026.** COPA: Continual Preference Optimization for Adaptive Prompt Injection Defense. CoRR. arXiv:2608.19982. doi:10.48550/arxiv.2608.19982

**PRISMA AI screen (include):** Continual preference optimization defence against adaptive prompt injection.

## Abstract (from the PRISMA record)

LLMs remain vulnerable to prompt injection attacks, where adversarial instructions embedded in user inputs or external content manipulate model behavior and bypass safeguards. Existing defenses are predominantly static, relying on fixed alignment objectives or attack-specific filtering mechanisms that require redesign as new attack strategies emerge. While recent lifelong alignment methods address shifting user preferences, they do not account for adaptive adversaries that continually evolve to exploit weaknesses in previously learned defenses. This limitation is particularly important in real-world deployments, where evolving attack distributions necessitate continual adaptation without sacrificing robustness to previously encountered threats. We present COPA, a continual preference optimization framework that treats prompt-injection defense as a lifelong learning problem. Instead of one-time alignment, COPA incrementally incorporates feedback from newly observed attacks via GRPO-based optimization and uses margin-weighted experience replay to retain defenses against prior attack classes. This enables continuous adaptation to emerging threats while mitigating catastrophic forgetting and preserving general-purpose model capabilities. Across lifelong prompt injection attack streams, COPA reduces attack success rate by up to 6.3x and 4.4x on average compared to state-of-the-art defenses. These results highlight continual preference optimization as an effective paradigm for defending LLMs against adaptive adversaries.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[Model-Level Robustness Training]] | prevention_methodology | proposes-defence | We present COPA, a continual preference optimization framework that treats prompt-injection defense as a lifelong learning problem. |
<!-- literature:end -->

<!-- user-notes -->
## Notes
