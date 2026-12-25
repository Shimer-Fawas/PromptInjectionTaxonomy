---
type: prevention_methodology
tags: [prevention-methodology]
grounding: established
sources: ["[[Leong2026-InjExecDissociation]]", "[[Dou2026-Persistent]]", "[[Roy2026-MemSentry]]", "[[Sharma2026-SMSR]]", "[[Gowda2026-MEMSAD]]", "[[Shah2026-Auditing]]", "[[Tan2026-MemAudit]]"]
---
Validating or restricting what content can be written into a store the system later re-injects into its own context — long-term agent memory, a persisted user profile, a RAG index — so attacker-controlled content encountered during a task cannot silently become standing instruction for future sessions.

**Not this:** validating a one-off tool call or query before it executes (that is [[Structured Query and Command Validation]]); restricting who can read the store rather than what can be written to it (that is [[Least-Privilege Access Scoping]]).

Separate from general input sanitization because the target is specifically the write path into a *persistent, self-reinjecting* store — the failure mode (memory poisoning) recurs across sessions, unlike a single-turn ingestion issue.

<!-- literature:start -->
## Literature

**Grounding:** `established` (7 sources)

| Source | Relation | PRISMA status | Evidence (sentence from the record's abstract) |
|---|---|---|---|
| [[Leong2026-InjExecDissociation]] | measures | other_methods | (abstract not ingested; relation rests on the verified title and record) |
| [[Dou2026-Persistent]] | proposes-defence | ai_include / human:pending | ~ In this multi-step trojan attack paradigm, no individual step appears malicious on its own, but these steps can collectively turn untrusted text into persistent control content. |
| [[Roy2026-MemSentry]] | proposes-defence | other_methods | (abstract not ingested; relation rests on the verified title and record) |
| [[Sharma2026-SMSR]] | proposes-defence | other_methods | (abstract not ingested; relation rests on the verified title and record) |
| [[Gowda2026-MEMSAD]] | proposes-defence | other_methods | (abstract not ingested; relation rests on the verified title and record) |
| [[Shah2026-Auditing]] | related | ai_likely_exclude / human:pending | We present a state-transfer audit architecture for the agent harness. |
| [[Tan2026-MemAudit]] | related | other_methods | (abstract not ingested; relation rests on the verified title and record) |
<!-- literature:end -->
