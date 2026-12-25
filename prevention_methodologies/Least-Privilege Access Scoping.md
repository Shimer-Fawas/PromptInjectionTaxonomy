---
type: prevention_methodology
tags: [prevention-methodology]
grounding: established
sources: ["[[Shi2025-ProgEnt]]", "[[Costa2025]]", "[[Shavit2026-Least]]"]
---
Reducing the credentials, tool scope, filesystem paths, or API permissions available to the agent to the minimum needed for its task — scoped OAuth tokens, path allowlists, read-only database roles, restricted skill permissions — so a successful injection has less to reach even when it succeeds.

**Not this:** running the agent's execution inside an isolated environment rather than narrowing what it's authorized to touch (that is [[Sandboxing and Execution Isolation]]); a per-action checkpoint rather than a standing permission boundary (that is [[Human-in-the-Loop Approval]]).

Separate from sandboxing because it is a permissions fix (what the agent is *authorized* to do) rather than an isolation fix (what the agent is *physically able* to reach).

<!-- literature:start -->
## Literature

**Grounding:** `established` (3 sources)

| Source | Relation | PRISMA status | Evidence (sentence from the record's abstract) |
|---|---|---|---|
| [[Shi2025-ProgEnt]] | proposes-defence | ai_needs_human / human:pending | In this work, we introduce Progent, a novel framework that secures AI agents via privilege control. |
| [[Costa2025]] | proposes-defence | ai_needs_human / human:pending | ~ As AI agents become increasingly autonomous and capable, ensuring their security against vulnerabilities such as prompt injection becomes critical. |
| [[Shavit2026-Least]] | proposes-defence | ai_include / human:pending | — |
<!-- literature:end -->
