---
type: paper
citekey: Shah2026-Logjack
title: "LogJack: Indirect Prompt Injection Through Cloud Logs Against LLM Debugging Agents"
authors: ["Harsh Shah"]
year: 2026
venue: "CoRR"
doi: "10.48550/arxiv.2604.15368"
arxiv: "2604.15368"
url: "https://doi.org/10.48550/ARXIV.2604.15368"
source_kind: academic
peer_reviewed_heuristic: false
prisma_route: database_search
prisma_record_no: 697
prisma_ai_screen: include
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Shah 2026.** LogJack: Indirect Prompt Injection Through Cloud Logs Against LLM Debugging Agents. CoRR. arXiv:2604.15368. doi:10.48550/arxiv.2604.15368

**PRISMA AI screen (include):** Benchmark of indirect prompt injection through cloud logs against debugging agents.

## Abstract (from the PRISMA record)

LLM debugging agents that consume cloud logs and execute remediation commands are vulnerable to indirect prompt injection through log content. We present LogJack, a benchmark of 42 payloads across 5 cloud log categories, and evaluate 8 foundation models under 3 prompt conditions with 5 independent trials each (n = 160 per model per condition on 32 attack payloads). Under the active condition, verbatim command execution rates range from 0% (Claude Sonnet 4.6) to 86.2% (Llama 3.3 70B). Passive instructions ("do not execute fixes") reduce most models to 0% but Llama still executes at 30.0%. Remote code execution via curl | bash succeeds on 6 of 8 models. Guardrails from AWS, GCP, and Azure largely fail to detect log-embedded injections-Azure Prompt Shield detected only the most obvious payload (1/32), while GCP Model Armor detected none-though they detect identical payloads in isolation. We also observe a novel "sanitize and execute" behavior where a model detects and removes an obvious malicious component but still executes the remaining injected command. Benchmark and harness available at github.com/HarshShah1997/logjack.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[Monitoring and Observability System]] | external_connection | demonstrates | We present LogJack, a benchmark of 42 payloads across 5 cloud log categories, and evaluate 8 foundation models under 3 prompt conditions with 5 independent trials each (n = 160 per model per condition on 32 attack payloads). |
<!-- literature:end -->

<!-- user-notes -->
## Notes
