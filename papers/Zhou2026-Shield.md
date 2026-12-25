---
type: paper
citekey: Zhou2026-Shield
title: "From Shield to Target: Denial-of-Service Attacks on LLM-Based Agent Guardrails"
authors: ["Yuguang Zhou", "Xunguang Wang", "Pingchuan Ma", "Zhantong Xue", "Zhaoyu Wang", "Shuai Wang"]
year: 2026
venue: "arXiv"
doi: "10.48550/arxiv.2606.14517"
arxiv: "2606.14517"
url: "http://arxiv.org/abs/2606.14517v2"
source_kind: academic
peer_reviewed_heuristic: false
prisma_route: database_search
prisma_record_no: 530
prisma_ai_screen: needs_human
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Zhou et al. 2026.** From Shield to Target: Denial-of-Service Attacks on LLM-Based Agent Guardrails. arXiv. arXiv:2606.14517. doi:10.48550/arxiv.2606.14517

**PRISMA AI screen (needs_human):** DoS attack on guardrails delivered through injected data in agent contexts, related to defenses against prompt injection.

## Abstract (from the PRISMA record)

LLM-based guardrails have emerged as a highly effective defense against prompt injection and jailbreak attacks in autonomous agents. However, we reveal that the very reasoning and task-following capabilities enabling this protection introduce a novel vulnerability: attackers can inject crafted data to trap the guardrail in extended reasoning loops, effectuating a systematic denial-of-service (DoS) attack. To systematically expose this threat, we design a beam-search optimization framework that crafts natural-language payloads to maximize guardrail reasoning length, utilizing an LLM proposer guided by a strategy bank. Based on the observation of guardrail's schema-following nature, we also provide another attack framework driven by mechanism-aware structural mutations with less computational load. The attack efficacy is systematically evaluated in two parts. First, in standalone evaluations, the attack generalizes across diverse guardrail architectures, safety templates, and agent benchmarks. Payloads optimized on a single open-source surrogate successfully transfer to eight leading model backbones (e.g., Claude, GPT, Gemini, DeepSeek, and Qwen), achieving a 13--63$\times$ token amplification. Second, in end-to-end real-world agent deployments (web, desktop, code, and multi-agent systems), the attack reveals up to a 148$\times$ latency amplification. We show that a single poisoned document can saturate shared guardrail infrastructures, effectively starving co-located agents and paralyzing the entire system. By uncovering this availability flaw, our work underscores the urgent need to develop cost-bounded, reasoning-robust guardrails.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[Resources wasted or DDOS]] | result | demonstrates | ~ However, we reveal that the very reasoning and task-following capabilities enabling this protection introduce a novel vulnerability: attackers can inject crafted data to trap the guardrail in extended reasoning loops, effectuating a systematic ... |
<!-- literature:end -->

<!-- user-notes -->
## Notes
