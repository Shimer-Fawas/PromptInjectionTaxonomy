---
type: paper
citekey: Li2026-Self
title: "Self-Reflection Fine-Tuning: Enhancing Agent Security against Prompt Injection Attacks from Failure Experience"
authors: ["Hao Li", "Chaowei Xiao", "Zixuan Wang", "Fengyu Gao", "G. Edward Suh", "Ning Zhang", "Yi Zeng", "Yevgeniy Vorobeychik"]
year: 2026
venue: "CoRR"
doi: "10.48550/arxiv.2610.04269"
arxiv: "2610.04269"
url: "https://doi.org/10.48550/ARXIV.2610.04269"
source_kind: academic
peer_reviewed_heuristic: false
prisma_route: database_search
prisma_record_no: 1049
prisma_ai_screen: include
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Li et al. 2026.** Self-Reflection Fine-Tuning: Enhancing Agent Security against Prompt Injection Attacks from Failure Experience. CoRR. arXiv:2610.04269. doi:10.48550/arxiv.2610.04269

**PRISMA AI screen (include):** Fine-tuning defence making agents robust to prompt injection, evaluated on PI benchmarks.

## Abstract (from the PRISMA record)

Large language model (LLM) agents are increasingly deployed in tool-augmented environments, but their reliance on external inputs makes them highly vulnerable to prompt injection attacks that can hijack task objectives. Existing safety alignment methods rely on static expert trajectories or preference optimization, limiting their ability to generalize to adaptive attack patterns. In this work, we propose Self-Reflection Fine-Tuning (SRFT), a training framework that enables agents to improve robustness by learning from their own failure experiences under adversarial conditions. Instead of passively imitating expert behaviors, SRFT exposes the agent to compromised trajectories constructed via injected attacks, and leverages an expert model to generate structured self-reflection reasoning that contrasts unsafe and optimal actions. This reflective supervision teaches the agent to identify malicious instructions, reason about their consequences, and maintain alignment with the original user intent. We instantiate this framework in SR-Agent, built on Llama-3.1-8B-Instruct and Qwen3-8B, and evaluate it on both static and adaptive prompt injection benchmarks. Experimental results show that SRFT substantially reduces attack success rates while preserving task performance, and demonstrates strong generalization under adaptive attacks. These findings suggest that learning from failure via self-reflection is a promising direction for building robust and secure LLM agents. Our code is released at https://github.com/Eden-Wang1710/srft-repo.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[Model-Level Robustness Training]] | prevention_methodology | proposes-defence | ~ Large language model (LLM) agents are increasingly deployed in tool-augmented environments, but their reliance on external inputs makes them highly vulnerable to prompt injection attacks that can hijack task objectives. |
<!-- literature:end -->

<!-- user-notes -->
## Notes
