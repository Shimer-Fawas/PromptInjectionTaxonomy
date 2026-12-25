---
type: paper
citekey: Namiot2025-Investigating
title: "Investigating the Vulnerability of LLM-as-a-Judge Architectures to Prompt-Injection Attacks"
authors: ["Dmitry Namiot", "Narek Maloyan", "Bislan Ashinov"]
year: 2025
venue: "CoRR"
doi: "10.48550/arxiv.2505.13348"
arxiv: "2505.13348"
url: "https://doi.org/10.48550/ARXIV.2505.13348"
source_kind: academic
peer_reviewed_heuristic: false
prisma_route: database_search
prisma_record_no: 1529
prisma_ai_screen: include
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Namiot et al. 2025.** Investigating the Vulnerability of LLM-as-a-Judge Architectures to Prompt-Injection Attacks. CoRR. arXiv:2505.13348. doi:10.48550/arxiv.2505.13348

**PRISMA AI screen (include):** Studies prompt-injection attacks on LLM-as-a-Judge.

## Abstract (from the PRISMA record)

Large Language Models (LLMs) are increasingly employed as evaluators (LLM-as-a-Judge) for assessing the quality of machine-generated text. This paradigm offers scalability and cost-effectiveness compared to human annotation. However, the reliability and security of such systems, particularly their robustness against adversarial manipulations, remain critical concerns. This paper investigates the vulnerability of LLM-as-a-Judge architectures to prompt-injection attacks, where malicious inputs are designed to compromise the judge's decision-making process. We formalize two primary attack strategies: Comparative Undermining Attack (CUA), which directly targets the final decision output, and Justification Manipulation Attack (JMA), which aims to alter the model's generated reasoning. Using the Greedy Coordinate Gradient (GCG) optimization method, we craft adversarial suffixes appended to one of the responses being compared. Experiments conducted on the MT-Bench Human Judgments dataset with open-source instruction-tuned LLMs (Qwen2.5-3B-Instruct and Falcon3-3B-Instruct) demonstrate significant susceptibility. The CUA achieves an Attack Success Rate (ASR) exceeding 30\%, while JMA also shows notable effectiveness. These findings highlight substantial vulnerabilities in current LLM-as-a-Judge systems, underscoring the need for robust defense mechanisms and further research into adversarial evaluation and trustworthiness in LLM-based assessment frameworks.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[6 Content Moderation Agent]] | deployment_context | measures | This paper investigates the vulnerability of LLM-as-a-Judge architectures to prompt-injection attacks, where malicious inputs are designed to compromise the judge's decision-making process. |
<!-- literature:end -->

<!-- user-notes -->
## Notes
