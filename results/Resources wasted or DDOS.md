---
type: result
tags: [result]
grounding: established
sources: ["[[OWASP-Top10]]", "[[Liang2026-Mobius]]", "[[Zhou2026-Shield]]"]
---
Compute, API tokens, or quota consumed at a scale that costs money or denies service to legitimate users — an induced loop, a token-burn payload, a flood of model or tool calls.

Consumption must be the attack's **objective or its observable damage**. Every successful attack burns some tokens; that incidental cost is not this result. Tag it when the incident evidences the spend itself as the harm — a runaway agent loop, an inflated bill, degraded or unavailable service.

It earns its own entry because the response is capacity work — rate limits, quotas, loop breakers, spend caps — rather than the containment that [[Data exfiltrated]] or [[Arbitrary code executed]] demand.

<!-- literature:start -->
## Literature

**Grounding:** `established` (3 sources)

| Source | Relation | PRISMA status | Evidence (sentence from the record's abstract) |
|---|---|---|---|
| [[OWASP-Top10]] | defines | other_methods | (abstract not ingested; relation rests on the verified title and record) |
| [[Liang2026-Mobius]] | demonstrates | ai_include / human:pending | ~ Mobius Injection composes known indirect prompt injection and persistent agent components through a distinct structural mechanism named Semantic Closure, which induces sustained recursive execution of agent components through a single injection event. |
| [[Zhou2026-Shield]] | demonstrates | ai_needs_human / human:pending | ~ However, we reveal that the very reasoning and task-following capabilities enabling this protection introduce a novel vulnerability: attackers can inject crafted data to trap the guardrail in extended reasoning loops, effectuating a systematic ... |
<!-- literature:end -->
