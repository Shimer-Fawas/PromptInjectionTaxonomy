---
type: paper
citekey: Das2025-Commandsans
title: "CommandSans: Securing AI Agents with Surgical Precision Prompt Sanitization"
authors: ["Debeshee Das", "Luca Beurer-Kellner", "Marc Fischer", "Maximilian Baader"]
year: 2025
venue: "arXiv"
doi: "10.48550/arxiv.2510.08829"
arxiv: "2510.08829"
url: "http://arxiv.org/abs/2510.08829v1"
source_kind: academic
peer_reviewed_heuristic: false
prisma_route: database_search
prisma_record_no: 1412
prisma_ai_screen: include
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Das et al. 2025.** CommandSans: Securing AI Agents with Surgical Precision Prompt Sanitization. arXiv. arXiv:2510.08829. doi:10.48550/arxiv.2510.08829

**PRISMA AI screen (include):** Token-level sanitization defense against indirect prompt injections.

## Abstract (from the PRISMA record)

The increasing adoption of LLM agents with access to numerous tools and sensitive data significantly widens the attack surface for indirect prompt injections. Due to the context-dependent nature of attacks, however, current defenses are often ill-calibrated as they cannot reliably differentiate malicious and benign instructions, leading to high false positive rates that prevent their real-world adoption. To address this, we present a novel approach inspired by the fundamental principle of computer security: data should not contain executable instructions. Instead of sample-level classification, we propose a token-level sanitization process, which surgically removes any instructions directed at AI systems from tool outputs, capturing malicious instructions as a byproduct. In contrast to existing safety classifiers, this approach is non-blocking, does not require calibration, and is agnostic to the context of tool outputs. Further, we can train such token-level predictors with readily available instruction-tuning data only, and don't have to rely on unrealistic prompt injection examples from challenges or of other synthetic origin. In our experiments, we find that this approach generalizes well across a wide range of attacks and benchmarks like AgentDojo, BIPIA, InjecAgent, ASB and SEP, achieving a 7-10x reduction of attack success rate (ASR) (34% to 3% on AgentDojo), without impairing agent utility in both benign and malicious settings.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[Input Content Sanitization]] | prevention_methodology | proposes-defence | Instead of sample-level classification, we propose a token-level sanitization process, which surgically removes any instructions directed at AI systems from tool outputs, capturing malicious instructions as a byproduct. |
<!-- literature:end -->

<!-- user-notes -->
## Notes
