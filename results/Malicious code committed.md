---
type: result
tags: [result]
grounding: established
sources: ["[[Gong2026-Package]]", "[[Triedman2025-Multi]]", "[[Alsobeh2025-Shadowplay]]"]
---
Backdoors or vulnerabilities inserted into source code that reaches a **shared** artefact — a repository, a package, a build output, an IaC or pipeline definition — where other people or systems consume it.

Reaching the shared artefact is the requirement, and it is what the name records. A malicious edit made only to a local working copy and never pushed or published is [[Unauthorized write action]], or [[Persistent foothold established]] where it survives across sessions. The distinction is the response: a shared artefact means reverting the change *and* auditing every downstream consumer.

**Completeness (Guide §7).** Requires the shared artefact it reached: [[Git Repository]], [[CI-CD Pipeline]], or [[Agent Skill Registry]].

<!-- literature:start -->
## Literature

**Grounding:** `established` (3 sources)

| Source | Relation | PRISMA status | Evidence (sentence from the record's abstract) |
|---|---|---|---|
| [[Gong2026-Package]] | demonstrates | ai_include / human:pending | To bridge this gap, we introduce the package hallucination attack, where an attacker injects malicious prompts into benign rule files to induce coding agents to replace legitimate dependencies with attacker-controlled packages. |
| [[Triedman2025-Multi]] | demonstrates | ai_include / human:pending | ~ This results in a complete security breach, up to execution of arbitrary malicious code on the user's device or exfiltration of sensitive data from the user's containerized environment. |
| [[Alsobeh2025-Shadowplay]] | demonstrates | ai_include / human:pending | This paper presents ShadowPlay, a novel multi-layered defense framework specifically engineered to detect and mitigate two emerging threat vectors: role-based prompt injection attacks and dependency hallucination vulnerabilities. |
<!-- literature:end -->
