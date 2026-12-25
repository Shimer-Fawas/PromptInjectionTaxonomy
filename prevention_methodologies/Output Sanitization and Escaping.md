---
type: prevention_methodology
tags: [prevention-methodology]
grounding: established
sources: ["[[OWASP-LLM05-2025]]", "[[Metere2026-EgressMonitor]]", "[[Lan2026-Silent]]", "[[EchoLeak]]", "[[Wu2024-NewEra]]", "[[Tsigkopoulos2026-Exploitation]]", "[[Liu2024-Demystifying]]"]
---
Sanitizing or escaping model output before it is rendered, inserted into a DOM, or otherwise consumed downstream — preventing generated text from being interpreted as executable markup, script, or a live link (e.g. escaping HTML before DOM insertion, stripping markdown image/link tags from a chat response).

**Not this:** filtering untrusted content on the way *in* (that is [[Input Content Sanitization]]); disabling rendering of a whole content class outright rather than escaping it (that is [[Passive Content Rendering Restriction]]).

Separate from input sanitization because it closes the exfiltration or XSS channel at the point of consumption, which is the fix even when the ingestion path is never cleaned up.

<!-- literature:start -->
## Literature

**Grounding:** `established` (7 sources)

| Source | Relation | PRISMA status | Evidence (sentence from the record's abstract) |
|---|---|---|---|
| [[OWASP-LLM05-2025]] | defines | other_methods | (abstract not ingested; relation rests on the verified title and record) |
| [[Metere2026-EgressMonitor]] | proposes-defence | other_methods | (abstract not ingested; relation rests on the verified title and record) |
| [[Lan2026-Silent]] | related | ai_include / human:pending | We show that this workflow gives rise to implicit prompt injection: adversarial instructions embedded in automatically generated URL previews, including titles, metadata, and snippets, can introduce a system-level risk that we refer to as silent egress. |
| [[EchoLeak]] | related | ai_include / human:pending | ~ By chaining multiple bypasses--evading Microsoft’s XPIA (Cross Prompt Injection Attempt) classifier, circumventing link redaction with reference-style Markdown, exploiting auto-fetched images, and abusing a Microsoft Teams proxy allowed by the content ... |
| [[Wu2024-NewEra]] | related | other_methods | (abstract not ingested; relation rests on the verified title and record) |
| [[Tsigkopoulos2026-Exploitation]] | related | ai_needs_human / human:pending | Our analysis shows that the LLM usually does not create the underlying vulnerability itself; rather, it acts as a mediation layer, and in some tool-enabled settings as a confused deputy, carrying attacker influence into components that trust model-generated ... |
| [[Liu2024-Demystifying]] | related | ai_include / human:pending | ~ However, these capabilities theoretically introduce Remote Code Execution (RCE) vulnerabilities, enabling remote code execution through prompt injections. |
<!-- literature:end -->
