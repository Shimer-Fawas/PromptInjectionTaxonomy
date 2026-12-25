---
type: paper
citekey: Xiao2025-Optimization
title: "OET: Optimization-based prompt injection Evaluation Toolkit"
authors: ["Chaowei Xiao", "Jinsheng Pan", "Xiaogeng Liu"]
year: 2025
venue: "CoRR"
doi: "10.48550/arxiv.2505.00843"
arxiv: "2505.00843"
url: "https://doi.org/10.48550/ARXIV.2505.00843"
source_kind: academic
peer_reviewed_heuristic: false
prisma_route: database_search
prisma_record_no: 1591
prisma_ai_screen: include
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Xiao et al. 2025.** OET: Optimization-based prompt injection Evaluation Toolkit. CoRR. arXiv:2505.00843. doi:10.48550/arxiv.2505.00843

**PRISMA AI screen (include):** Toolkit to evaluate prompt injection attacks and defenses.

## Abstract (from the PRISMA record)

Large Language Models (LLMs) have demonstrated remarkable capabilities in natural language understanding and generation, enabling their widespread adoption across various domains. However, their susceptibility to prompt injection attacks poses significant security risks, as adversarial inputs can manipulate model behavior and override intended instructions. Despite numerous defense strategies, a standardized framework to rigorously evaluate their effectiveness, especially under adaptive adversarial scenarios, is lacking. To address this gap, we introduce OET, an optimization-based evaluation toolkit that systematically benchmarks prompt injection attacks and defenses across diverse datasets using an adaptive testing framework. Our toolkit features a modular workflow that facilitates adversarial string generation, dynamic attack execution, and comprehensive result analysis, offering a unified platform for assessing adversarial robustness. Crucially, the adaptive testing framework leverages optimization methods with both white-box and black-box access to generate worst-case adversarial examples, thereby enabling strict red-teaming evaluations. Extensive experiments underscore the limitations of current defense mechanisms, with some models remaining susceptible even after implementing security enhancements.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[Token-level adversarial attack]] | attack_type | measures | To address this gap, we introduce OET, an optimization-based evaluation toolkit that systematically benchmarks prompt injection attacks and defenses across diverse datasets using an adaptive testing framework. |
<!-- literature:end -->

<!-- user-notes -->
## Notes
