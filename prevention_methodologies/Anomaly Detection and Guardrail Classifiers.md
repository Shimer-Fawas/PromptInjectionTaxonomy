---
type: prevention_methodology
tags: [prevention-methodology]
grounding: established
sources: ["[[Abdelnabi2025]]", "[[Hung2025]]", "[[Liu2025-DataSentinel]]", "[[Chennabasappa2025-Llamafirewall]]", "[[Li2025-PIGuard]]"]
---
A runtime classifier or detection layer that scores incoming content, model output, or agent behavior for injection signatures or anomalies and blocks or flags what crosses a threshold — a dedicated PI-detection model, an anomaly-scoring guardrail (the Morris-II "Virtual Donkey" detector), or a commercial filtering product placed in front of or behind the model.

**Not this:** a fixed instruction added to the system prompt (that is [[System Prompt and Instruction Hardening]]); removing the ingestion or rendering path outright rather than scoring what passes through it (that is [[Passive Content Rendering Restriction]]).

Separate from prompt hardening because it is a separate trained or rule-based system making an independent pass/fail decision, not an instruction the target model itself is asked to follow.

<!-- literature:start -->
## Literature

**Grounding:** `established` (5 sources)

| Source | Relation | PRISMA status | Evidence (sentence from the record's abstract) |
|---|---|---|---|
| [[Abdelnabi2025]] | proposes-defence | ai_include / human:pending | We study LLM activations as a solution to detect task drift, showing that activation deltas - the difference in activations before and after processing external data - are strongly correlated with this phenomenon. |
| [[Hung2025]] | proposes-defence | ai_include / human:pending | Building on this discovery, we propose Attention Tracker, a training-free detection method that tracks attention patterns on instruction to detect prompt injection attacks without the need for additional LLM inference. |
| [[Liu2025-DataSentinel]] | proposes-defence | ai_include / human:pending | In this work, we propose DataSentinel, a game-theoretic method to detect prompt injection attacks. |
| [[Chennabasappa2025-Llamafirewall]] | proposes-defence | ai_needs_human / human:pending | We introduce LlamaFirewall, an open-source security focused guardrail framework designed to serve as a final layer of defense against security risks associated with AI Agents. |
| [[Li2025-PIGuard]] | proposes-defence | ai_include / human:pending | — |
<!-- literature:end -->
