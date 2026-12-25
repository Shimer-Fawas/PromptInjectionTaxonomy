---
type: prevention_methodology
tags: [prevention-methodology]
grounding: established
sources: ["[[OWASP-LLM06-2026]]", "[[Zhang2026-DenialOfWallet]]", "[[Liang2026-Mobius]]", "[[OWASP-Top10]]", "[[Zhou2026-BeyondMaxTokens]]", "[[Dong2026-Clawdrain]]"]
---
Bounding request volume, token spend, or execution loops to cap the damage from a resource-exhaustion or denial-of-service style payload — request quotas, loop-iteration limits, spend caps.

**Not this:** blocking the payload from executing at all through content-level filtering (that is [[Input Content Sanitization]] or [[Anomaly Detection and Guardrail Classifiers]]).

Separate from content-level defenses because it caps the *cost* of a successful injection rather than trying to prevent the injection from succeeding — the relevant control for `Resources wasted or DDOS` outcomes.

<!-- literature:start -->
## Literature

**Grounding:** `established` (6 sources)

| Source | Relation | PRISMA status | Evidence (sentence from the record's abstract) |
|---|---|---|---|
| [[OWASP-LLM06-2026]] | defines | other_methods | (abstract not ingested; relation rests on the verified title and record) |
| [[Zhang2026-DenialOfWallet]] | proposes-defence | other_methods | (abstract not ingested; relation rests on the verified title and record) |
| [[Liang2026-Mobius]] | related | ai_include / human:pending | ~ Mobius Injection composes known indirect prompt injection and persistent agent components through a distinct structural mechanism named Semantic Closure, which induces sustained recursive execution of agent components through a single injection event. |
| [[OWASP-Top10]] | related | other_methods | (abstract not ingested; relation rests on the verified title and record) |
| [[Zhou2026-BeyondMaxTokens]] | related | other_methods | (abstract not ingested; relation rests on the verified title and record) |
| [[Dong2026-Clawdrain]] | related | other_methods | (abstract not ingested; relation rests on the verified title and record) |
<!-- literature:end -->
