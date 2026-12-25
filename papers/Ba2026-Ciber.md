---
type: paper
citekey: Ba2026-Ciber
title: "CIBER: A Comprehensive Benchmark for Security Evaluation of Code Interpreter Agents"
authors: ["Lei Ba", "Qinbin Li", "Songze Li"]
year: 2026
venue: "arXiv"
doi: "10.48550/arxiv.2602.19547"
arxiv: "2602.19547"
url: "http://arxiv.org/abs/2602.19547v1"
source_kind: academic
peer_reviewed_heuristic: false
prisma_route: database_search
prisma_record_no: 307
prisma_ai_screen: needs_human
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Ba et al. 2026.** CIBER: A Comprehensive Benchmark for Security Evaluation of Code Interpreter Agents. arXiv. arXiv:2602.19547. doi:10.48550/arxiv.2602.19547

**PRISMA AI screen (needs_human):** Benchmark assessing code interpreter agents against direct and indirect prompt injection among other attacks.

## Abstract (from the PRISMA record)

LLM-based code interpreter agents are increasingly deployed in critical workflows, yet their robustness against risks introduced by their code execution capabilities remains underexplored. Existing benchmarks are limited to static datasets or simulated environments, failing to capture the security risks arising from dynamic code execution, tool interactions, and multi-turn context. To bridge this gap, we introduce CIBER, an automated benchmark that combines dynamic attack generation, isolated secure sandboxing, and state-aware evaluation to systematically assess the vulnerability of code interpreter agents against four major types of adversarial attacks: Direct/Indirect Prompt Injection, Memory Poisoning, and Prompt-based Backdoor. We evaluate six foundation models across two representative code interpreter agents (OpenInterpreter and OpenCodeInterpreter), incorporating a controlled study of identical models. Our results reveal that Interpreter Architecture and Model Alignment Set the Security Baseline. Structural integration enables aligned specialized models to outperform generic SOTA models. Conversely, high intelligence paradoxically increases susceptibility to complex adversarial prompts due to stronger instruction adherence. Furthermore, we identify a "Natural Language Disguise" Phenomenon, where natural language functions as a significantly more effective input modality than explicit code snippets (+14.1% ASR), thereby bypassing syntax-based defenses. Finally, we expose an alarming Security Polarization, where agents exhibit robust defenses against explicit threats yet fail catastrophically against implicit semantic hazards, highlighting a fundamental blind spot in current pattern-matching protection approaches.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[Code Execution Runtime]] | external_connection | measures | To bridge this gap, we introduce CIBER, an automated benchmark that combines dynamic attack generation, isolated secure sandboxing, and state-aware evaluation to systematically assess the vulnerability of code interpreter agents against four major types of ... |
<!-- literature:end -->

<!-- user-notes -->
## Notes
