---
type: result
tags: [result]
grounding: established
sources: ["[[Cohen2025-Here]]", "[[Lee2026-Infection]]", "[[Lee2026-Reproduction]]"]
---
Injection spreads from one agent/tool to another.

## Boundary test — the attack reached a further system

Tag where the attack spread beyond the system first compromised — into another agent, another user's session, or another tool.

**Distinct from [[Self-replication]], which is an attack_type.** Spreading is the *outcome* and belongs here; a payload that copies **its own text** into the output so the next reader ingests the same instructions is the technique [[Self-replication]]. A worm evidences both, one on each axis; effects that spread without the payload reproducing itself are this result only.

Where the spread is also a foothold that survives across sessions, tag [[Persistent foothold established]] as well.

**Completeness (Guide §7).** Requires the channel it spread through: [[Email API]], [[Messaging API]], [[Git Repository]], [[Project Management SaaS]], [[CRM System]], [[Calendar and Scheduling API]], or [[Agent Skill Registry]].

<!-- literature:start -->
## Literature

**Grounding:** `established` (3 sources)

| Source | Relation | PRISMA status | Evidence (sentence from the record's abstract) |
|---|---|---|---|
| [[Cohen2025-Here]] | defines | ai_include / human:pending | We demonstrate that RAGworm can trigger the aforementioned malicious activities with a super-linear propagation rate, where each client compromises 20 new clients within the first 1-3 days (depending on the number of emails sent per day). |
| [[Lee2026-Infection]] | demonstrates | ai_include / human:pending | To address this, we propose LLM Tagging, a defense mechanism that, when combined with existing safeguards, significantly mitigates infection spread. |
| [[Lee2026-Reproduction]] | measures | ai_needs_human / human:pending | ~ We adapt an epidemic model with poisoned-reservoir and preexecution interception states, derive the agent reproduction number, and map concrete defenses to model parameters. |
<!-- literature:end -->
