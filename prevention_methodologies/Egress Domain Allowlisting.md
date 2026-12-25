---
type: prevention_methodology
tags: [prevention-methodology]
grounding: partial
sources: ["[[Lan2026-Silent]]", "[[Rehberger2024-Trust]]", "[[Metere2026-EgressMonitor]]", "[[EchoLeak]]"]
---
Restricting outbound requests the model or its rendered output can trigger to a pre-approved set of destinations — an admin-curated URL/domain allowlist, a trusted-proxy requirement, or blocking requests to attacker-controlled hosts outright (Salesforce Trusted URLs Enforcement, OpenAI's `url_safe`).

**Not this:** disabling the fetch mechanism entirely regardless of destination (that is [[Passive Content Rendering Restriction]]); validating the content of the request body rather than its destination (that is [[Output Sanitization and Escaping]]).

Separate from a rendering ban because it preserves the feature (links and images still work) while closing the attacker-chosen-destination channel specifically.

<!-- literature:start -->
## Literature

**Grounding:** `partial` (4 sources)

| Source | Relation | PRISMA status | Evidence (sentence from the record's abstract) |
|---|---|---|---|
| [[Lan2026-Silent]] | measures | ai_include / human:pending | Our ablation results indicate that defenses applied at the prompt layer offer limited protection, while controls at the system and network layers, such as domain allowlisting and redirect-chain analysis, are considerably more effective. |
| [[Rehberger2024-Trust]] | related | ai_include / human:pending | This paper compiles real-world exploits and proof-of concept examples, based on the research conducted and publicly documented by the author, demonstrating how prompt injection undermines the CIA triad and poses ongoing risks to cybersecurity and AI systems ... |
| [[Metere2026-EgressMonitor]] | related | other_methods | (abstract not ingested; relation rests on the verified title and record) |
| [[EchoLeak]] | related | ai_include / human:pending | We analyze why existing defenses failed, and outline a set of engineering mitigations including prompt partitioning, enhanced input/output filtering, provenance-based access control, and strict content security policies. |
<!-- literature:end -->
