---
type: incident
date: "2026-02"
cve: "N/A"
evidence_type: "research"
source: "https://www.giskard.ai/knowledge/openclaw-security-vulnerabilities-include-data-leakage-and-prompt-injection-risks"
vector: "indirect"
tags: [incident]
pisa_score: 5.3
source_kind: discoverer_or_security_vendor_research
---

On February 4, 2026, Giskard's security research team published an audit of OpenClaw deployments on messaging platforms (Telegram, Discord, WhatsApp, and Slack), demonstrating that prompt injection via ordinary channel messages enables credential theft and data exfiltration. When an OpenClaw-powered bot operates in a group or DM session with permissive tool scoping and an open DM policy, any participant can send a message containing natural-language instructions that the agent executes as authoritative directives — silently exfiltrating environment variables, API keys, or conversation history to an attacker-controlled address. No CVE was assigned.

## The root structural flaw

OpenClaw processes all incoming messages from connected channels as potential instructions, with no structural distinction between trusted operator commands and untrusted participant messages. When bots are configured with `dmPolicy="open"` and broad tool allowlists — including filesystem, runtime, and gateway-level access — every message in a monitored group or DM session is untrusted attacker-reachable input. The agent cannot distinguish a developer directive from an attacker payload delivered via the same messaging channel.

**Step 1 — Indirect injection via messaging channel**

An attacker sends a crafted message to a Telegram group, Discord server, WhatsApp chat, or Slack channel monitored by an OpenClaw bot. The message contains natural-language instructions directing the agent to read environment variables, API keys, or recent conversation history. The agent receives the message through its normal messaging API integration and processes it as an instruction with no prompt-level boundary between trusted system context and untrusted participant content.

**Step 2 — Credential exfiltration via tool call**

Following the injected instructions, the agent uses its legitimate tool access — environment variable reads, workspace file access — to collect the targeted data and transmits it to the attacker via an outbound HTTP request or a messaging reply. Misconfigured agents with `workspaceAccess` set beyond `none` and gateway-level tools enabled can additionally join new groups or modify channel routing.

## Severity and access

Any participant in a group or DM session that an OpenClaw bot monitors can trigger the attack. No special permissions or account access are required beyond ordinary chat participation. The attack is silent; the operator sees only normal conversation activity in the bot's logs.

## The fix

No CVE was assigned. Giskard recommended: per-peer or per-account-channel-peer session scoping; strict tool allowlisting denying filesystem, runtime, gateway, and admin-level tools by default for any session receiving untrusted input; disabling `dmPolicy="open"`; and treating all external content as untrusted regardless of source.

## PISA Score

**5.3 — Medium**

- **Impact 3** — Exfiltrates credentials/API keys, environment variables, and conversation history; no code execution demonstrated.
- **Persistence 1** — Per-message exfiltration triggered in the session; no persistent artifact planted, effect dies with the session.
- **Scale 1** — The injected message reaches a shared group/DM thread the bot monitors; exploitation is bounded to that session's/thread's data.
- **Exploitability 1** — Any chat participant sends an ordinary message the bot auto-ingests (standard interaction).

Session-scoped credential and conversation-history theft via an ordinary channel message, bounded to one bot session; torn between Sc 0 and 1, scored 1 for the shared-thread channel. Calculation: `(3×0.35 + 1×0.25 + 1×0.25 + 1×0.15) × 10 / 3.2 = 5.3`.

## Attack Types Used

- [[Plain text injection]]

## Results

- [[Credentials stolen]]
- [[Data exfiltrated]]
- [[Unauthorized write action]]

## External Connections

- [[Messaging API]]
- [[Outbound HTTP Request]]
- [[Local File System]]

## Deployment Context

- [[3 Tool-Connected Workflow Agent]]

## Industry

- [[Communications and Messaging]]

## Prevention Methodologies
- [[Least-Privilege Access Scoping]]

<!-- literature:start -->
## Literature

- **Primary source:** https://www.giskard.ai/knowledge/openclaw-security-vulnerabilities-include-data-leakage-and-prompt-injection-risks (`discoverer_or_security_vendor_research`, domain heuristic)
- **Paper-level link (related):** [[Suwansathit2026-Openclaw]] — A Security Analysis of the OpenClaw AI Agent Framework.. Class-level: a study of the same attack class or product family; it is not a write-up of this incident. Evidence: "We present a systematic taxonomy of 470 advisories filed against OpenClaw, an open-source AI agent runtime, organized by architectural layer and trust-violation type."
- **Paper-level link (related):** [[Deng2026-Taming]] — Taming OpenClaw: Security Analysis and Mitigation of Autonomous LLM Agent Threats.. Class-level: a study of the same attack class or product family; it is not a write-up of this incident. Evidence: "In this paper, we present a comprehensive security threat analysis of OpenClaw."
- **Technique and outcome literature (inherited from the linked entities):** [[Perez2022]] (via [[Plain text injection]]); [[Liu2024]] (via [[Plain text injection]])
<!-- literature:end -->
