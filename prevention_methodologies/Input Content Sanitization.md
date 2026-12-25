---
type: prevention_methodology
tags: [prevention-methodology]
grounding: established
sources: ["[[Cheng2026-Pisanitizer]]", "[[Das2025-Commandsans]]"]
---
Stripping, normalizing, or neutralizing untrusted content before it reaches the model's context — removing hidden markup, unescaping-then-flagging suspicious encodings, or filtering known injection markers out of retrieved documents, emails, or web pages.

**Not this:** sanitizing what the *model produces* (that is [[Output Sanitization and Escaping]]); restricting *where the model may send* content (that is [[Egress Domain Allowlisting]]).

Separate from output sanitization because it defends the ingestion boundary — a different code path and a different owning team than the rendering boundary.

<!-- literature:start -->
## Literature

**Grounding:** `established` (2 sources)

| Source | Relation | PRISMA status | Evidence (sentence from the record's abstract) |
|---|---|---|---|
| [[Cheng2026-Pisanitizer]] | proposes-defence | ai_include / human:pending | In this work, we propose PISanitizer, which first pinpoints and sanitizes potential injected tokens (if any) in a context before letting a backend LLM generate a response, thereby eliminating the influence of the injected instruction. |
| [[Das2025-Commandsans]] | proposes-defence | ai_include / human:pending | Instead of sample-level classification, we propose a token-level sanitization process, which surgically removes any instructions directed at AI systems from tool outputs, capturing malicious instructions as a byproduct. |
<!-- literature:end -->
