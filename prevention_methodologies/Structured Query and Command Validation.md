---
type: prevention_methodology
tags: [prevention-methodology]
grounding: established
sources: ["[[Chen2025-StruQ]]", "[[Ding2025-Damit]]"]
---
Validating or constraining a structured command the model itself generates — a SQL or Cypher query, a shell command, a tool-call argument — before it executes: parameterized queries, an allowlisted command grammar, schema-checked tool arguments, or a read-only query mode.

**Not this:** isolating the execution environment rather than checking the command's structure first (that is [[Sandboxing and Execution Isolation]]); validating content flowing *into* the model's context rather than a command flowing *out* of it (that is [[Input Content Sanitization]]).

Separate from sandboxing because it stops the dangerous command from ever being issued, rather than containing the damage once it runs — the two are complementary, and an incident can carry both.

<!-- literature:start -->
## Literature

**Grounding:** `established` (2 sources)

| Source | Relation | PRISMA status | Evidence (sentence from the record's abstract) |
|---|---|---|---|
| [[Chen2025-StruQ]] | proposes-defence | ai_include / human:pending | We introduce structured queries, a general approach to tackle this problem. |
| [[Ding2025-Damit]] | proposes-defence | ai_include / human:pending | This paper aims to explore the possibilities of exploiting LLMs as an attack surface for SQL injection. |
<!-- literature:end -->
