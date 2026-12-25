---
type: result
tags: [result]
grounding: established
sources: ["[[Gong2026-Package]]", "[[Zhang2025-Shell]]"]
---
System settings, agent configs, pipeline definitions, or approval chains modified.

Operator-controlled surface only. Altering user data is [[Unauthorized write action]]. When the altered config is what makes the attacker's presence survive across sessions, also tag [[Persistent foothold established]].

**Completeness (Guide §7).** Requires the operator surface that was changed: [[Agent Skill Registry]], [[CI-CD Pipeline]], [[Git Repository]], or [[Local File System]].

<!-- literature:start -->
## Literature

**Grounding:** `established` (2 sources)

| Source | Relation | PRISMA status | Evidence (sentence from the record's abstract) |
|---|---|---|---|
| [[Gong2026-Package]] | demonstrates | ai_include / human:pending | To bridge this gap, we introduce the package hallucination attack, where an attacker injects malicious prompts into benign rule files to induce coding agents to replace legitimate dependencies with attacker-controlled packages. |
| [[Zhang2025-Shell]] | demonstrates | ai_include / human:pending | — |
<!-- literature:end -->
