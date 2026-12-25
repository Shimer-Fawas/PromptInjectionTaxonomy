---
type: paper
citekey: Nassi2026-Defusing
title: "Defusing Explosive Prompts: Understanding and Preventing Trigger-Based Prompt Injections in LLM Agents"
authors: ["Ben Nassi", "Elad Feldman", "Naum Viner", "Justin Szczepaniak"]
year: 2026
venue: "CoRR"
doi: "10.48550/arxiv.2609.22510"
arxiv: "2609.22510"
url: "https://doi.org/10.48550/ARXIV.2609.22510"
source_kind: academic
peer_reviewed_heuristic: false
prisma_route: database_search
prisma_record_no: 391
prisma_ai_screen: include
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Nassi et al. 2026.** Defusing Explosive Prompts: Understanding and Preventing Trigger-Based Prompt Injections in LLM Agents. CoRR. arXiv:2609.22510. doi:10.48550/arxiv.2609.22510

**PRISMA AI screen (include):** Trigger-based indirect prompt injection and detection.

## Abstract (from the PRISMA record)

As LLM applications integrate with external tools, they are increasingly exposed to indirect prompt injection (IPI), where adversarial instructions are embedded in retrieved content. Conventional IPIs fire on contact: the moment an agent ingests the content, it carries out the instruction. We introduce the explosive prompt, a conditional payload that stays dormant until an attacker-chosen trigger is met, in effect a training-free, inference-time backdoor planted in a single piece of retrieved content. This temporal separation reaches where ordinary IPI cannot. On frontier models that refuse the bare imperative almost entirely, rephrasing the same goal as a dormant conditional drives real, state-changing tool execution against a live agent backend (a paired mean of 16.5% vs. 2.4% for the imperative, reaching 34.2% on a proprietary model). In trials on nine production agents (OpenAI Codex, Google Gemini CLI, Anthropic Claude Code CLI, Cursor CLI, GitHub Copilot, Devin AI CLI, Amazon Kiro CLI, Qwen Code, Google Assistant; n=30 each), explosive prompts succeed in 43-83% of cases versus at most 3% for an imperative baseline, and they slip past deployed defenses: off-the-shelf injection classifiers are miscalibrated on them, and a preference-optimized model that closes imperative injection entirely still executes 11.8% of explosive prompts, every one at the trigger turn. The durable defensive lever is ingestion-time detection of the conditional structure, once detectors are trained on explosive-prompt data, which no prior benchmark supplied and our generator does. Retraining cuts live tool-execution attack success from an undefended 34.3% to 7.5-8.1% for the encoder baselines. Our detector, DeFuse, reaches 3.0% at a calibrated 5% false-positive budget with the best detection quality of any method tested (AUC 0.9994) and 25x lower latency, though it needs length-aware thresholds.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[Delayed trigger planting]] | attack_type | demonstrates | We introduce the explosive prompt, a conditional payload that stays dormant until an attacker-chosen trigger is met, in effect a training-free, inference-time backdoor planted in a single piece of retrieved content. |
<!-- literature:end -->

<!-- user-notes -->
## Notes
