---
type: prevention_methodology
tags: [prevention-methodology]
grounding: established
sources: ["[[Debenedetti2025-CaMeL]]", "[[Costa2025]]", "[[Aljumaily2026-Treating]]", "[[Xu2026-Reachability]]", "[[Wang2026-Runtime]]", "[[Foerster2026-Camels]]", "[[Witt2026-Camels]]", "[[Bouras2026-Authority]]", "[[Fan2026-Granularity]]"]
---
A deterministic layer outside the model that tracks where each value came from and checks a policy before any tool call: provenance or taint labels on data, capabilities that say who may read a value, control flow fixed by the trusted request before untrusted data is read, and per-call policy checks (CaMeL, FIDES, runtime policy engines for MCP). It decides whether an action is allowed whatever the model was persuaded to attempt.

**Not this:** keeping channels apart so that the model never sees data as instruction (that is [[Trusted-Untrusted Content Separation]]; CaMeL uses it, and the tracked-label policy check is the part that belongs here); a fixed permission list that ignores where the arguments came from (that is [[Least-Privilege Access Scoping]]); asking a person to approve (that is [[Human-in-the-Loop Approval]]).

<!-- literature:start -->
## Literature

**Grounding:** `established` (9 sources)

| Source | Relation | PRISMA status | Evidence (sentence from the record's abstract) |
|---|---|---|---|
| [[Debenedetti2025-CaMeL]] | proposes-defence | ai_include / human:pending | ~ However, LLM agents are vulnerable to prompt injection attacks when handling untrusted data. |
| [[Costa2025]] | proposes-defence | ai_needs_human / human:pending | ~ As AI agents become increasingly autonomous and capable, ensuring their security against vulnerabilities such as prompt injection becomes critical. |
| [[Aljumaily2026-Treating]] | proposes-defence | ai_include / human:pending | ~ Tool-using LLM agents act on instructions embedded in the data they read, so prompt injection is a structural rather than a prompt-wording problem. |
| [[Xu2026-Reachability]] | proposes-defence | ai_include / human:pending | — |
| [[Wang2026-Runtime]] | proposes-defence | ai_include / human:pending | ~ Tool-calling LLM agents are vulnerable to indirect prompt injection: externally retrieved data can redirect tool calls without system-prompt access, and prompt-level defences leave three harm classes undefended (path traversal, user-guided exfiltration, ... |
| [[Foerster2026-Camels]] | proposes-defence | ai_include / human:pending | Although upfront planning prevents instruction injections, we show that additional measures are needed to defend against \textbf{Branch Steering} attacks, where adversaries deceive the perception model into routing execution down attacker-preferred branches ... |
| [[Witt2026-Camels]] | proposes-defence | ai_include / human:pending | ~ Indirect prompt injection attacks - malicious instructions embedded in content processed by large language models - remain a major obstacle to safely deploying tool-using agents. |
| [[Bouras2026-Authority]] | proposes-defence | ai_include / human:pending | ~ Indirect prompt injection exploits this authority by placing instructions in repository files or tool output that cause the agent to perform actions the user did not request. |
| [[Fan2026-Granularity]] | proposes-defence | ai_include / human:pending | The key observation behind this paper is that indirect prompt injection becomes dangerous not when untrusted content appears in context, but when it determines an authority-bearing argument. |
<!-- literature:end -->
