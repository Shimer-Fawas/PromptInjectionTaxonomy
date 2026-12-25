---
type: paper
citekey: Liu2025-DataSentinel
title: "DataSentinel: A Game-Theoretic Detection of Prompt Injection Attacks"
authors: ["Liu Y.", "Jia Y.", "Jia J.", "Song D.", "Gong N.Z."]
year: 2025
venue: "Proceedings - IEEE Symposium on Security and Privacy"
doi: "10.1109/sp61157.2025.00250"
arxiv: "2504.11358"
url: "https://www.scopus.com/pages/publications/105009319038?origin=resultslist"
source_kind: academic
peer_reviewed_heuristic: true
prisma_route: database_search
prisma_record_no: 1429
prisma_ai_screen: include
prisma_human_decision: pending
in_references_bib: true
tags: [paper]
---
<!-- literature:start -->
**Liu et al. 2025.** DataSentinel: A Game-Theoretic Detection of Prompt Injection Attacks. Proceedings - IEEE Symposium on Security and Privacy. arXiv:2504.11358. doi:10.1109/sp61157.2025.00250

**PRISMA AI screen (include):** Game-theoretic detection method for prompt injection attacks.

## Abstract (from the PRISMA record)

LLM-integrated applications and agents are vulnerable to prompt injection attacks, where an attacker injects prompts into their inputs to induce attacker-desired outputs. A detection method aims to determine whether a given input is contaminated by an injected prompt. However, existing detection methods have limited effectiveness against state-of-the-art attacks, let alone adaptive ones. In this work, we propose DataSentinel, a game-theoretic method to detect prompt injection attacks. Specifically, DataSentinel fine-tunes an LLM to detect inputs contaminated with injected prompts that are strategically adapted to evade detection. We formulate this as a minimax optimization problem, with the objective of fine-tuning the LLM to detect strong adaptive attacks. Furthermore, we propose a gradient-based method to solve the minimax optimization problem by alternating between the inner max and outer min problems. Our evaluation results on multiple benchmark datasets and LLMs show that DataSentinel effectively detects both existing and adaptive prompt injection attacks. Our code and data are available at: https://github.com/liu00222/Open-Prompt-Injection.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[Anomaly Detection and Guardrail Classifiers]] | prevention_methodology | proposes-defence | In this work, we propose DataSentinel, a game-theoretic method to detect prompt injection attacks. |
<!-- literature:end -->

<!-- user-notes -->
## Notes
