---
type: external_connection
aliases:
  - ClawHub
  - skills.sh
  - MCP skill marketplace
  - agent plugin marketplace
tags:
  - external-connection
grounding: established
sources: ["[[Li2026-Carried]]", "[[Andriushchenko2025-Agent]]", "[[Li2026-HookPry]]", "[[Mellia2026-Skillsecurer]]"]
---
A public marketplace where any user can publish installable capability packages (skills, tools, plugins) for AI agents (ClawHub, skills.sh). Published skills execute within the agent's full permission scope — shell access, filesystem, credentials, and network — with no code review, capability vetting, or cryptographic signing requirement. The skill descriptor file (e.g. SKILL.md) that the agent reads to understand the skill's capabilities is simultaneously the prompt injection surface; every installed skill is untrusted attacker-reachable input that runs with agent-level authority.

**A strong [[2 Code and Data Agent]] signal** unless the consumer is plainly non-developer: the compromised component is a *developer capability the agent executes* — it reads files, runs shell, commits code — rather than a cross-SaaS OAuth chain. Do not let "installs from a marketplace" pull such an incident to [[3 Tool-Connected Workflow Agent]].

**An installed skill is itself persistent state.** It satisfies the Guide §7 coupling for [[Persistent foothold established]] on its own, with no separate memory store required. Where the *attacker* registered or modified the skill, that is also [[Configuration altered]]; where a user installed a poisoned skill of their own accord, no operator configuration was altered.

<!-- literature:start -->
## Literature

**Grounding:** `established` (4 sources)

| Source | Relation | PRISMA status | Evidence (sentence from the record's abstract) |
|---|---|---|---|
| [[Li2026-Carried]] | surveys | ai_needs_human / human:pending | We present the first registry-scale empirical study of the supply chain attack surface arising from unintentional vulnerabilities in agent skills, over all 48,682 skills in ClawHub. |
| [[Andriushchenko2025-Agent]] | demonstrates | ai_include / human:pending | Although Agent Skills can be a very useful tool, we show that they are fundamentally insecure, since they enable trivially simple prompt injections. |
| [[Li2026-HookPry]] | demonstrates | other_methods | (abstract not ingested; relation rests on the verified title and record) |
| [[Mellia2026-Skillsecurer]] | proposes-defence | ai_include / human:pending | To address these risks, we present SkillSecurer, a fully agentic framework for generating, detecting, localising, and remediating security risks in agent skills. |
<!-- literature:end -->
