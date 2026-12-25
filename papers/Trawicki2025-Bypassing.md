---
type: paper
citekey: Trawicki2025-Bypassing
title: "Bypassing Prompt Injection and Jailbreak Detection in LLM Guardrails"
authors: ["Stefan Trawicki", "William Hackett", "Lewis Birch", "Peter Garraghan", "Neeraj Suri"]
year: 2025
venue: "CoRR"
doi: "10.48550/arxiv.2504.11168"
arxiv: "2504.11168"
url: "https://doi.org/10.48550/ARXIV.2504.11168"
source_kind: academic
peer_reviewed_heuristic: false
prisma_route: database_search
prisma_record_no: 1397
prisma_ai_screen: include
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Trawicki et al. 2025.** Bypassing Prompt Injection and Jailbreak Detection in LLM Guardrails. CoRR. arXiv:2504.11168. doi:10.48550/arxiv.2504.11168

**PRISMA AI screen (include):** Shows evasion of prompt injection and jailbreak detection guardrails.

## Abstract (from the PRISMA record)

Large Language Models (LLMs) guardrail systems are designed to protect against prompt injection and jailbreak attacks. However, they remain vulnerable to evasion techniques. We demonstrate two approaches for bypassing LLM prompt injection and jailbreak detection systems via traditional character injection methods and algorithmic Adversarial Machine Learning (AML) evasion techniques. Through testing against six prominent protection systems, including Microsoft's Azure Prompt Shield and Meta's Prompt Guard, we show that both methods can be used to evade detection while maintaining adversarial utility achieving in some instances up to 100% evasion success. Furthermore, we demonstrate that adversaries can enhance Attack Success Rates (ASR) against black-box targets by leveraging word importance ranking computed by offline white-box models. Our findings reveal vulnerabilities within current LLM protection mechanisms and highlight the need for more robust guardrail systems.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[Perplexity BrowseSafe Classifier Bypass — 36% Prompt Injection Pass Rate via Encoding Attacks]] | incident | related | We demonstrate two approaches for bypassing LLM prompt injection and jailbreak detection systems via traditional character injection methods and algorithmic Adversarial Machine Learning (AML) evasion techniques. |
<!-- literature:end -->

<!-- user-notes -->
## Notes
