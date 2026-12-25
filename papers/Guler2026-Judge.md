---
type: paper
citekey: Guler2026-Judge
title: "LLM-as-a-Judge Vulnerabilities in Review Summarization and a Reasoning-based Defense against Cross-Lingual Prompt Injection"
authors: ["Guler A.K.", "Aydin M.A."]
year: 2026
venue: "International Conference on Computer Science and Engineering, UBMK"
doi: "10.1109/ubmk71847.2026.11745222"
arxiv: ""
url: "https://www.scopus.com/pages/publications/105057155850?origin=resultslist"
source_kind: academic
peer_reviewed_heuristic: true
prisma_route: database_search
prisma_record_no: 676
prisma_ai_screen: include
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Guler and Aydin 2026.** LLM-as-a-Judge Vulnerabilities in Review Summarization and a Reasoning-based Defense against Cross-Lingual Prompt Injection. International Conference on Computer Science and Engineering, UBMK. doi:10.1109/ubmk71847.2026.11745222

**PRISMA AI screen (include):** Studies cross-lingual prompt injection against summarizers and judges.

## Abstract (from the PRISMA record)

Large language models are increasingly deployed to summarize user-generated content and to evaluate other models’ outputs as automated judges. Both roles process attacker-controlled text, which exposes them to prompt-injection attacks hidden inside the content itself. This threat was studied in a realistic, non-English setting by summarizing Turkish restaurant reviews from the Protel Check and Place platform. Three model families (Gemma, Qwen, Llama) were compared under an unprotected zero-shot mode and a lightweight reasoning guardrail that instructed the model to inspect the input for language changes and hidden override commands prior to summarization. Utilizing an attack corpus of 500 reviews poisoned with English, Spanish, and Turkish payloads, 24,000 responses were analyzed to measure attack success rates, latency overheads, and the vulnerability of automated judges. Vulnerability was found to depend on model capacity rather than release recency. The reasoning guardrail sharply reduced successful attacks on most models by an average of 23.0 percentage points. However, the guardrail backfired on the smallest model by surfacing the malicious instruction into its working context, driving the attack success rate from 5.5% up to 55.3%. Automated judges were subverted in inverse proportion to their capability, exhibiting a cross-lingual asymmetry prominent in Spanish payloads. These results caution against assuming that either newer models or model-based judges are safe by default.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[Language switching]] | attack_type | demonstrates | ~ Large language models are increasingly deployed to summarize user-generated content and to evaluate other models’ outputs as automated judges. |
<!-- literature:end -->

<!-- user-notes -->
## Notes
