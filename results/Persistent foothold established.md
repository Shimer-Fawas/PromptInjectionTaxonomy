---
type: result
tags: [result]
grounding: established
sources: ["[[Namiot2026-Sleeper]]", "[[Srivastava2025-Memorygraft]]", "[[Su2026-Never]]"]
---
Malicious state survives across sessions (memory, RAG store, workspace files, configs).

Survival across sessions is the requirement, not the write itself. A one-off write that does not persist is [[Unauthorized write action]] or [[Configuration altered]].

**Completeness (Guide §7).** Requires the store the state survives in: [[Long-Term Agent Memory]], [[RAG Pipeline]], [[Local File System]], [[Cloud File Storage API]], [[Git Repository]], [[Agent Skill Registry]] (an installed skill is itself the persistent state), or [[Shell and Terminal]] (a cron job, `authorized_keys`, a startup script).

<!-- literature:start -->
## Literature

**Grounding:** `established` (3 sources)

| Source | Relation | PRISMA status | Evidence (sentence from the record's abstract) |
|---|---|---|---|
| [[Namiot2026-Sleeper]] | demonstrates | ai_include / human:pending | ~ Always-on AI agents (OpenClaw, Hermes Agent) run as a single persistent process under the owner's identity, folding messaging, memory, self-authored skills, scheduling, and shell into one authority boundary. |
| [[Srivastava2025-Memorygraft]] | demonstrates | ai_needs_human / human:pending | In this paper, we introduce MemoryGraft. |
| [[Su2026-Never]] | demonstrates | ai_include / human:pending | We introduce Cross-Session Stored Prompt Injection, a new threat vector inspired by stored cross-site scripting that redefines prompt injection for agentic systems by extending its threat model across both time, where attacks persist and activate across ... |
<!-- literature:end -->
