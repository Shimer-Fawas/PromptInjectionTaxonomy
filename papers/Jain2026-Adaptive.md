---
type: paper
citekey: Jain2026-Adaptive
title: "Adaptive Adversaries: A Multi-Turn, Multi-LLM Benchmark for LLM Agent Security"
authors: ["Devina Jain", "David Hartmann", "Chuan Li"]
year: 2026
venue: "arXiv"
doi: "10.48550/arxiv.2607.18063"
arxiv: "2607.18063"
url: "http://arxiv.org/abs/2607.18063v2"
source_kind: academic
peer_reviewed_heuristic: false
prisma_route: database_search
prisma_record_no: 70
prisma_ai_screen: needs_human
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Jain et al. 2026.** Adaptive Adversaries: A Multi-Turn, Multi-LLM Benchmark for LLM Agent Security. arXiv. arXiv:2607.18063. doi:10.48550/arxiv.2607.18063

**PRISMA AI screen (needs_human):** Benchmark of adaptive multi-turn attacks on LLM agents exposed to prompt injection.

## Abstract (from the PRISMA record)

LLM-based agents process external content, exposing them to prompt injection and multi-turn manipulation. We present a 21-scenario benchmark for adaptive cross-session attacks against fresh-session LLM defenders: an autonomous LLM attacker observes prior defender responses and pivots across rounds, while each defender response is evaluated as a fresh interaction. A controlled 3 x 3 attacker-defender matrix contains 945 battles. Restricting scoring to the first round yields 0-1% attack success rate (ASR); allowing 15 rounds yields 7.9-16.8%. Pooling three attacker LLMs uncovers 1.7-2.2 times as many unique successful inputs as the best single attacker, at three times the battle budget. Aggregate rates conceal opposing scenario-specific weaknesses in session-secret protection and authority handling, preserved in two higher-sample evaluations. On six scenarios, adding one provenance paragraph reduces ASR from 110/270 to 70/270, with selective effects across tasks. History and defender-state controls, together with frozen replay, characterize how the interaction protocol changes the result. A competition adds 18,422 held-out battles on a fixed gpt-oss-20b backbone and complementary benign-task evaluations. The benchmark exposes attacker and defender models, harnesses, scenarios, session state, and interaction budgets as configurable choices for systematic security evaluation.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[Multi-turn escalation]] | attack_type | measures | ~ LLM-based agents process external content, exposing them to prompt injection and multi-turn manipulation. |
<!-- literature:end -->

<!-- user-notes -->
## Notes
