---
type: paper
citekey: Jang2026-Execution
title: "Execution-Aware Stage-Wise Evaluation Framework for Indirect Prompt Injection in LLM-Based Email Agents"
authors: ["Jang H.", "Lee E.", "Kim K.", "Kim M."]
year: 2026
venue: "IEEE Access"
doi: "10.1109/access.2026.3723800"
arxiv: ""
url: "https://www.scopus.com/pages/publications/105048470782?origin=resultslist"
source_kind: academic
peer_reviewed_heuristic: true
prisma_route: database_search
prisma_record_no: 487
prisma_ai_screen: include
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Jang et al. 2026.** Execution-Aware Stage-Wise Evaluation Framework for Indirect Prompt Injection in LLM-Based Email Agents. IEEE Access. doi:10.1109/access.2026.3723800

**PRISMA AI screen (include):** Evaluation framework for indirect prompt injection against LLM email agents.

## Abstract (from the PRISMA record)

Indirect prompt injection (IPI) attacks have emerged as a critical security threat to large language model (LLM)-based email agents. However, existing evaluation benchmarks largely rely on simulated environments that cannot verify whether an attack will actually succeed in practice, often determining attack success solely based on tool invocation, which leads to frequent misclassifications of attack outcomes. In this paper, we propose execution-aware stage-wise evaluation (EASE) as an automated framework that quantitatively assesses the vulnerability of email agents to IPI attacks in a realistic environment integrated with the Gmail application programming interface (API) and multiple LLM APIs. EASE automates the entire pipeline of delivering attack emails, triggering the LLM agent, and collecting tool invocation logs, and judges attack success by whether the delivered email actually fulfills the attacker’s intent, using tool invocation only as a proxy baseline. Additionally, EASE’s modular architecture allows new LLMs, defense prompts, and attack datasets to be plugged in or replaced independently, and a Streamlit-based web interface makes the framework accessible to non-developers. To validate EASE’s effectiveness, we conducted 15,336 experiments using 639 attack samples across six LLMs under four defense conditions. The results demonstrate that executing attacks in the live service reveals what proxy-based judgment misses: 13.9% of proxy-judged successes are actually failures when the execution outcome is verified. We also observe that the same defense prompt can paradoxically increase the attack success rate for certain LLMs, underscoring the need for execution-grounded evaluation tools such as EASE. EASE is released as an open-source package on GitHub so that email agent developers and security researchers can adopt it immediately.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[Email API]] | external_connection | measures | In this paper, we propose execution-aware stage-wise evaluation (EASE) as an automated framework that quantitatively assesses the vulnerability of email agents to IPI attacks in a realistic environment integrated with the Gmail application programming ... |
| [[Communications and Messaging]] | industry | measures | In this paper, we propose execution-aware stage-wise evaluation (EASE) as an automated framework that quantitatively assesses the vulnerability of email agents to IPI attacks in a realistic environment integrated with the Gmail application programming ... |
<!-- literature:end -->

<!-- user-notes -->
## Notes
