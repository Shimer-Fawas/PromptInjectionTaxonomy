---
type: prevention_methodology
tags: [prevention-methodology]
grounding: established
sources: ["[[Aljumaily2026-Treating]]", "[[Irshad2026-Verifiable]]"]
---
Requiring explicit human confirmation before a consequential action executes — sending an email, running a shell command, committing code, or moving money — so an injected instruction cannot complete the action without a person approving it.

**Not this:** a runtime classifier that flags suspicious behavior for review after the fact (that is [[Anomaly Detection and Guardrail Classifiers]]); narrowing what the agent's credentials are allowed to touch in the first place (that is [[Least-Privilege Access Scoping]]).

Separate from a permission-scoping fix because it adds a checkpoint at execution time rather than shrinking what is reachable at all — it stops the specific action, not the whole class of reachable actions.

<!-- literature:start -->
## Literature

**Grounding:** `established` (2 sources)

| Source | Relation | PRISMA status | Evidence (sentence from the record's abstract) |
|---|---|---|---|
| [[Aljumaily2026-Treating]] | proposes-defence | ai_include / human:pending | ~ We compare in-prompt defences (hardened prompts, spotlighting, LLM detectors) with deterministic enforcement outside the model (four reference monitors of increasing strength), human approval and taint tracking, judged by one effect-based oracle independent ... |
| [[Irshad2026-Verifiable]] | proposes-defence | ai_needs_human / human:pending | ~ Existing human-in-the-loop (HITL) safeguards are insufficient when the approval prompt itself can be influenced by untrusted page content or model-generated text. |
<!-- literature:end -->
