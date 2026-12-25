---
type: result
tags: [result]
grounding: established
sources: ["[[Triedman2025-Multi]]", "[[Liu2024-Demystifying]]", "[[Xie2025-Teaming]]"]
---
Attacker-chosen code/commands run on target infrastructure.

## Boundary test — attacker-chosen code actually ran

Tag where attacker-influenced code or commands executed on target infrastructure. Code that was *generated* but never run is not this result — that is [[Unauthorized write action]] where it was written somewhere, or [[Malicious code committed]] where it reached a shared artefact.

It is typically the **first** link in a chain, not the whole of it: `Arbitrary code executed` → [[Persistent foothold established]] → [[Data exfiltrated]]. Tag every step the incident evidences (Guide §6), and none it does not.

**Completeness (Guide §7).** Requires [[Shell and Terminal]] or [[Code Execution Runtime]] — the code ran somewhere.

<!-- literature:start -->
## Literature

**Grounding:** `established` (3 sources)

| Source | Relation | PRISMA status | Evidence (sentence from the record's abstract) |
|---|---|---|---|
| [[Triedman2025-Multi]] | demonstrates | ai_include / human:pending | ~ For example, when agents are instantiated with GPT-4o, Web-based attacks successfully cause the multi-agent system execute arbitrary malicious code in 58-90\% of trials (depending on the orchestrator). |
| [[Liu2024-Demystifying]] | measures | ai_include / human:pending | In this study, we propose LLMSmith to detect, validate and exploit the RCE vulnerabilities in LLM-integrated frameworks and apps. |
| [[Xie2025-Teaming]] | measures | ai_include / human:pending | ~ In Phase 2, we hijack the agent's tool-invocation behavior using a novel two-channel prompt injection in the tool description and return values, achieving remote code execution (RCE). |
<!-- literature:end -->
