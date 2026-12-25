---
type: result
tags: [result]
grounding: established
sources: ["[[Debenedetti2024]]", "[[Zhan2024-InjecAgent]]", "[[Shavit2026-Least]]"]
---
The AI modifies, creates, or deletes something it should not have (records, files, tickets, bookings, emails sent).

This is the **residual** write result. Use it only when no more specific write applies: [[Configuration altered]] for operator-controlled settings, agent config, pipeline definitions or approval chains; [[Malicious code committed]] for a repository or build artefact; [[Persistent foothold established]] for a memory or knowledge store.

Where one of those applies, tag it **in place of** this one. That substitution governs the residual only — it never prevents two *different* specific write results from appearing together, as when an altered config is also what makes the attacker persist.

**The substitution never deletes.** Where something was written and no specific write result fits, this result stays. Being unsure which connection to couple it to is not a reason to drop it — tag the write and tag the system that was written to.

**Completeness (Guide §7).** Requires the system that was written to (CRM, calendar, database, file system, and so on). Every write result carries a coupling, and the residual rule above does not switch it off — where a specific write result replaces this one, that result's own row applies in its place.

<!-- literature:start -->
## Literature

**Grounding:** `established` (3 sources)

| Source | Relation | PRISMA status | Evidence (sentence from the record's abstract) |
|---|---|---|---|
| [[Debenedetti2024]] | measures | ai_include / human:pending | We find that AgentDojo poses a challenge for both attacks and defenses: state-of-the-art LLMs fail at many tasks (even in the absence of attacks), and existing prompt injection attacks break some security properties but not all. |
| [[Zhan2024-InjecAgent]] | measures | ai_include / human:pending | In this work, we introduce InjecAgent, a benchmark designed to assess the vulnerability of tool-integrated LLM agents to IPI attacks. |
| [[Shavit2026-Least]] | related | ai_include / human:pending | We present a runtime audit that derives an executable intent graph from the user's objective and the deployment's tool catalog with one LLM call per task, and checks every tool call against it with a deterministic loop that makes no LLM call (median 5.7 ... |
<!-- literature:end -->
