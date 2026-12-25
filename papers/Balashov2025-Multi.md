---
type: paper
citekey: Balashov2025-Multi
title: "Multi-Stage Prompt Inference Attacks on Enterprise LLM Systems"
authors: ["Andrii Balashov", "Olena Ponomarova", "Xiaohua Zhai"]
year: 2025
venue: "arXiv"
doi: "10.48550/arxiv.2507.15613"
arxiv: "2507.15613"
url: "http://arxiv.org/abs/2507.15613v1"
source_kind: academic
peer_reviewed_heuristic: false
prisma_route: database_search
prisma_record_no: 1586
prisma_ai_screen: needs_human
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Balashov et al. 2025.** Multi-Stage Prompt Inference Attacks on Enterprise LLM Systems. arXiv. arXiv:2507.15613. doi:10.48550/arxiv.2507.15613

**PRISMA AI screen (needs_human):** Studies multi-stage attacks using indirect prompt injections and spotlighting defense in enterprise LLMs.

## Abstract (from the PRISMA record)

Large Language Models (LLMs) deployed in enterprise settings (e.g., as Microsoft 365 Copilot) face novel security challenges. One critical threat is prompt inference attacks: adversaries chain together seemingly benign prompts to gradually extract confidential data. In this paper, we present a comprehensive study of multi-stage prompt inference attacks in an enterprise LLM context. We simulate realistic attack scenarios where an attacker uses mild-mannered queries and indirect prompt injections to exploit an LLM integrated with private corporate data. We develop a formal threat model for these multi-turn inference attacks and analyze them using probability theory, optimization frameworks, and information-theoretic leakage bounds. The attacks are shown to reliably exfiltrate sensitive information from the LLM's context (e.g., internal SharePoint documents or emails), even when standard safety measures are in place. We propose and evaluate defenses to counter such attacks, including statistical anomaly detection, fine-grained access control, prompt sanitization techniques, and architectural modifications to LLM deployment. Each defense is supported by mathematical analysis or experimental simulation. For example, we derive bounds on information leakage under differential privacy-based training and demonstrate an anomaly detection method that flags multi-turn attacks with high AUC. We also introduce an approach called "spotlighting" that uses input transformations to isolate untrusted prompt content, reducing attack success by an order of magnitude. Finally, we provide a formal proof of concept and empirical validation for a combined defense-in-depth strategy. Our work highlights that securing LLMs in enterprise settings requires moving beyond single-turn prompt filtering toward a holistic, multi-stage perspective on both attacks and defenses.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[Multi-turn escalation]] | attack_type | related | In this paper, we present a comprehensive study of multi-stage prompt inference attacks in an enterprise LLM context. |
| [[Enterprise SaaS and Productivity]] | industry | demonstrates | In this paper, we present a comprehensive study of multi-stage prompt inference attacks in an enterprise LLM context. |
<!-- literature:end -->

<!-- user-notes -->
## Notes
