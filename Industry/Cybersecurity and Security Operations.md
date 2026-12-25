---
type: industry
aliases: [Security Operations, SOC, Pentesting, Red Team, Malware Analysis, Threat Intelligence, Bug Bounty, Application Security]
tags: [industry]
grounding: established
sources: ["[[Vilches2025-Cybersecurity]]", "[[Pandey2026-Poisoning]]", "[[Gazani2026-Architecting]]", "[[Simoes2026-Design]]"]
---
Deployments built to read hostile input on purpose: AI SOC analysts, malware-analysis assistants, AI penetration-testing agents and bug-bounty hackbots, vulnerability scanners and threat-intelligence summarisers.

## Sector profile
- **Characteristic data:** malware samples, logs and alerts, scan output, responses from systems under test, vulnerability reports, and the operator's own credentials, prompts and scope documents.
- **Regulatory regime:** no single regime. Program scope and rules of engagement apply, together with the incident-handling duties of the organisation that runs the tool.
- **Distinctive stakes:** the attacker chooses the input by design, so a compromised security agent gives the adversary a foothold inside the defender or leaks the tester's own tooling and credentials. A manipulated verdict, such as a malware sample declared benign, can suppress detection.

## Boundary rule
Use when the deployment's job is to analyse, test or defend against hostile systems or content. A general coding assistant used by a security engineer is not this sector. An AI malware analyst reading attacker-written samples is. Do not use it for a vendor that merely sells security products if the deployment itself is a general assistant.

<!-- literature:start -->
## Literature

**Grounding:** `established` (4 sources)

| Source | Relation | PRISMA status | Evidence (sentence from the record's abstract) |
|---|---|---|---|
| [[Vilches2025-Cybersecurity]] | demonstrates | ai_include / human:pending | We demonstrate how AI-powered cybersecurity tools can be turned against themselves through prompt injection attacks. |
| [[Pandey2026-Poisoning]] | demonstrates | ai_include / human:pending | ~ We call this setting \emph{log-substrate prompt injection}. |
| [[Gazani2026-Architecting]] | related | ai_include / human:pending | We present a comprehensive experimental evaluation mapped to the MITRE ATLAS taxonomy, assessing the framework against diverse prompt injections. |
| [[Simoes2026-Design]] | related | ai_needs_human / human:pending | ~ LLM-based multi-agent systems using the Model Context Protocol (MCP) are being adopted to automate these tasks, but their autonomy and tool access expose them to attacks such as tool poisoning, indirect prompt injection, and confused deputy exploitation. |
<!-- literature:end -->
