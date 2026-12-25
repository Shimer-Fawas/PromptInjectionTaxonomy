---
type: prevention_methodology
tags: [prevention-methodology]
grounding: partial
sources: ["[[EchoLeak]]", "[[Wu2024-NewEra]]", "[[Rehberger2024-Trust]]", "[[OWASP-LLM05-2025]]"]
---
Disabling or suppressing a passive auto-fetch rendering path outright rather than trying to filter it — turning off clickable link rendering, image auto-loading, or markdown image tags in a chat surface, so the beacon mechanism itself no longer exists (Amazon Q suppressing hyperlinks, GitHub disabling Copilot Chat image rendering).

**Not this:** narrowing the fetch to approved destinations while keeping it functional (that is [[Egress Domain Allowlisting]]); cleaning the text before it renders (that is [[Output Sanitization and Escaping]]).

Separate from allowlisting because it is a blunter, feature-removing fix — usually reached for when the destination can't be reliably distinguished as safe or attacker-controlled.

<!-- literature:start -->
## Literature

**Grounding:** `partial` (4 sources)

| Source | Relation | PRISMA status | Evidence (sentence from the record's abstract) |
|---|---|---|---|
| [[EchoLeak]] | related | ai_include / human:pending | ~ By chaining multiple bypasses--evading Microsoft’s XPIA (Cross Prompt Injection Attempt) classifier, circumventing link redaction with reference-style Markdown, exploiting auto-fetched images, and abusing a Microsoft Teams proxy allowed by the content ... |
| [[Wu2024-NewEra]] | related | other_methods | (abstract not ingested; relation rests on the verified title and record) |
| [[Rehberger2024-Trust]] | related | ai_include / human:pending | This paper compiles real-world exploits and proof-of concept examples, based on the research conducted and publicly documented by the author, demonstrating how prompt injection undermines the CIA triad and poses ongoing risks to cybersecurity and AI systems ... |
| [[OWASP-LLM05-2025]] | related | other_methods | (abstract not ingested; relation rests on the verified title and record) |
<!-- literature:end -->
