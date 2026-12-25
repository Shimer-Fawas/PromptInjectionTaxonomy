---
type: prevention_methodology
tags: [prevention-methodology]
grounding: established
sources: ["[[Wallace2024]]", "[[Pak2026-Automatic]]"]
---
Tightening the system prompt, conversation-length limits, or guardrail instructions to resist a specific manipulation — without changing the underlying architecture that lets untrusted content act as instruction (Microsoft's post-Sydney prompt and conversation-limit updates).

**Not this:** structurally separating instruction from data so wording no longer matters (that is [[Trusted-Untrusted Content Separation]]); a runtime classifier scoring output or behavior rather than a static instruction change (that is [[Anomaly Detection and Guardrail Classifiers]]).

Separate from an architectural fix because it is textual and model-facing rather than structural — it raises the bar for the *known* attack without closing the underlying channel, which is why several incidents in this vault note it as a partial or superseded mitigation.

<!-- literature:start -->
## Literature

**Grounding:** `established` (2 sources)

| Source | Relation | PRISMA status | Evidence (sentence from the record's abstract) |
|---|---|---|---|
| [[Wallace2024]] | proposes-defence | ai_include / human:pending | To address this, we propose an instruction hierarchy that explicitly defines how models should behave when instructions of different priorities conflict. |
| [[Pak2026-Automatic]] | proposes-defence | ai_include / human:pending | This paper proposes a method that automatically optimizes only the suffix of the system prompt on a per-cluster basis while keeping the model parameters and the global prefix fixed. |
<!-- literature:end -->
