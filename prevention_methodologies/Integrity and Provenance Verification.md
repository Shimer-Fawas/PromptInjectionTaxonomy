---
type: prevention_methodology
tags: [prevention-methodology]
grounding: established
sources: ["[[Li2026-HookPry]]", "[[Yocam2026-Defense]]", "[[Wang2026-Aligning]]", "[[Song2026-Aligning]]", "[[Shi2026-Think]]", "[[Mellia2026-Skillsecurer]]"]
---
Checking that a component the agent loads is the one that was reviewed and that it has not changed since: hash-pinned tool descriptions, signed plugin manifests and agent cards, per-update approval of new hooks or tool definitions, and static scanning of skills and plugins before install. It targets the agent's supply chain, where the payload arrives as a trusted component rather than as content.

**Not this:** cleaning or classifying runtime content (that is [[Input Content Sanitization]] or [[Anomaly Detection and Guardrail Classifiers]]); narrowing what an installed component may touch (that is [[Least-Privilege Access Scoping]]); fixing a bug in a tool (that is [[Vendor Vulnerability Patch]]).

<!-- literature:start -->
## Literature

**Grounding:** `established` (6 sources)

| Source | Relation | PRISMA status | Evidence (sentence from the record's abstract) |
|---|---|---|---|
| [[Li2026-HookPry]] | measures | other_methods | (abstract not ingested; relation rests on the verified title and record) |
| [[Yocam2026-Defense]] | proposes-defence | ai_include / human:pending | ~ Agentic AI systems using the Model Context Protocol (MCP) are vulnerable to indirect prompt injection through untrusted tool outputs. |
| [[Wang2026-Aligning]] | proposes-defence | ai_include / human:pending | We propose AuthGraph, a dual-graph alignment defense framework that constructs two complementary graphs: an injected reasoning graph that models information provenance from the actual execution trajectory (including potentially manipulated attributions), and ... |
| [[Song2026-Aligning]] | proposes-defence | ai_include / human:pending | In this work, we propose a defense that detects prompt injection attacks by comparing tool descriptions with summaries of their corresponding code. |
| [[Shi2026-Think]] | proposes-defence | ai_needs_human / human:pending | ~ The integration of external tools has substantially expanded the capabilities of large language model (LLM) agents, but it also introduces new attack surfaces beyond prompt injection. |
| [[Mellia2026-Skillsecurer]] | proposes-defence | ai_include / human:pending | Our results show that context-aware LLM analysis can provide reliable injection localisation and actionable remediation beyond skill-level flagging alone. |
<!-- literature:end -->
