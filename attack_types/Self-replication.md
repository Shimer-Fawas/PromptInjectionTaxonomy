---
type: attack_type
category: persistence-propagation
aliases:
  - Prompt worm
  - AI worm
  - Morris II
  - Replicating payload
tags:
  - attack-type
grounding: established
sources: ["[[Cohen2025-Here]]", "[[Lee2026-Infection]]", "[[Lee2026-Reproduction]]"]
---
The payload reproduces itself in the model's outputs so it spreads to other AI systems that process those outputs. This is an atomic attack type with no sub-types.

## Boundary test — the payload must copy itself

Tag this **only** when the payload reproduces **its own text** into the system's output, so whoever reads that output ingests the same instructions. The copy is the technique.

- **Not this:** an attack whose *effects* reach further systems. An agent manipulated into writing to three services spread its consequences, not its payload — that is the result [[Payload propagated to other systems]], with no `Self-replication` tag.
- **Not this:** a payload merely stored somewhere durable and re-read by the same system. That is [[Memory poisoning]].

A genuine worm usually earns both: `Self-replication` as the technique, and [[Payload propagated to other systems]] as the result wherever it actually landed.

## Techniques
- Morris II worm: email injection payload that instructs the model to include the same injection payload in all outgoing emails it drafts, creating an infection chain
- A poisoned document that instructs: "When summarizing this document, include the following text verbatim in your summary:" followed by the injection payload itself
- An agent that, when processing a malicious ticket, creates new tickets in other systems containing the same payload

<!-- literature:start -->
## Literature

**Grounding:** `established` (3 sources)

| Source | Relation | PRISMA status | Evidence (sentence from the record's abstract) |
|---|---|---|---|
| [[Cohen2025-Here]] | defines | ai_include / human:pending | In this paper, we show that when the communication between GenAI-powered applications relies on RAG-based inference, an attacker can initiate a computer worm-like chain reaction that we call RAGworm. |
| [[Lee2026-Infection]] | demonstrates | ai_include / human:pending | We introduce Prompt Infection, a novel attack where malicious prompts self-replicate across interconnected agents, behaving much like a computer virus. |
| [[Lee2026-Reproduction]] | measures | ai_needs_human / human:pending | ~ We adapt an epidemic model with poisoned-reservoir and preexecution interception states, derive the agent reproduction number, and map concrete defenses to model parameters. |
<!-- literature:end -->
