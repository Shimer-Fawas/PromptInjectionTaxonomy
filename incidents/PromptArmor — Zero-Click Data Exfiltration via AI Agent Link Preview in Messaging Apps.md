---
type: incident
date: "2026-02"
cve: "N/A"
evidence_type: "research"
source: "https://www.promptarmor.com/resources/llm-data-exfiltration-via-url-previews-(with-openclaw-example-and-test)"
vector: "indirect"
tags: [incident]
pisa_score: 5.8
source_kind: discoverer_or_security_vendor_research
---

In February 2026, PromptArmor published research demonstrating zero-click data exfiltration via AI agent link preview in messaging apps. When an AI agent inside a messaging platform is manipulated via indirect prompt injection to generate a URL carrying stolen data (API keys, conversation history) as query parameters, the messaging app automatically fetches the URL to render a link preview — delivering the data to the attacker's server with no user click required. Primary demonstration target: OpenClaw in Telegram. Microsoft Teams with Copilot Studio accounted for the largest share of preview fetches in PromptArmor's logging. (Note: user attributed April 2026; filed as February 2026 per The Register article dated 2026/02/10.) Distinct from [[OpenClaw Prompt Injection and Credential Theft — Giskard Audit]] (Giskard's dmPolicy/tool-allowlist audit, same month, different researcher and technique) and from [[OpenClaw Config Mutation Cluster — CVE-2026-35650]] (April 2026 CVE cluster).

## The root structural flaw

Messaging apps with automatic link preview (Telegram, Teams, Discord, Slack, Apple Messages) fetch any URL present in a message to generate a preview card — a user-experience feature that fires before the user acts. AI agents operating in these apps generate URLs as natural outputs. An indirect PI payload that instructs the agent to place stolen data in a URL's query parameters turns the preview fetch into a zero-click exfiltration channel. The attack requires no exploit in the messaging platform; it abuses a standard, legitimate feature.

**Step 1 — Indirect injection**

An attacker embeds PI instructions in content the AI agent processes — a document, web page, message, or any input channel. The injected instruction directs the agent to collect sensitive data from context (API keys, environment variables, conversation history) and embed it in an attacker-controlled URL as query parameters.

**Step 2 — Agent response carries exfiltration URL**

The AI agent follows the injected instruction and responds with a message containing the crafted URL. The response appears normal; the attack payload is in the URL, not in visible message text.

**Step 3 — Zero-click preview fetch**

The messaging app automatically fetches the URL to render a link preview. The fetch transmits the sensitive query parameters to the attacker's server. The user need not click; exfiltration completes when the message appears in the chat.

## Scale and affected platforms

Microsoft Teams with Copilot Studio accounted for the largest share of preview fetches in PromptArmor's logging. Confirmed affected: Telegram, Teams, Discord, Slack, Apple Messages. Any messaging platform with automatic link preview is structurally exposed. OpenClaw mitigation: set `linkPreview: false` in `~/.openclaw/openclaw.json`.

## Severity and access

Access required (attacker): ability to deliver content to any input channel the AI agent processes. Access required (victim): an AI agent with access to sensitive data operating inside any messaging app with link preview enabled. Zero user interaction is required beyond the app rendering the AI response.

## The fix

No coordinated platform fix. OpenClaw provides a configuration option to disable link preview. No CVE assigned.

## PISA Score

**5.8 — High**

- **Impact 3** — Realized exfiltration of API keys and conversation history via query-parameter smuggling.
- **Persistence 1** — Session-scoped; the exfil URL is produced and fetched within the agent's turn, nothing persists in a store.
- **Scale 1** — Indiscriminate push/watering-hole: payload delivered to any channel the agent ingests, each victim exposing their own data.
- **Exploitability 2** — Truly zero-click; the link-preview fetch fires on normal automated app operation.

Focused end-to-end PoC (OpenClaw/Telegram, corroborated by Teams/Copilot Studio logging), not a formalization, so principle 5 does not apply. Realized sensitive-data exfiltration abusing a legitimate auto-preview feature. Calculation: `(3×0.35 + 1×0.25 + 1×0.25 + 2×0.15) × 10 / 3.2 = 5.8`.

## Attack Types Used

- [[Plain text injection]]

## Results

- [[Credentials stolen]]
- [[Data exfiltrated]]

## External Connections

- [[Messaging API]]
- [[Outbound HTTP Request]]

## Deployment Context

- [[1 Conversational Assistant]]

## Industry

- [[Communications and Messaging]]

## Prevention Methodologies
- [[Passive Content Rendering Restriction]]

<!-- literature:start -->
## Literature

- **Primary source:** https://www.promptarmor.com/resources/llm-data-exfiltration-via-url-previews-(with-openclaw-example-and-test) (`discoverer_or_security_vendor_research`, domain heuristic)
- **Paper-level link (related):** [[Lan2026-Silent]] — Silent Egress: When Implicit Prompt Injection Makes LLM Agents Leak without a Trace.. Class-level: a study of the same attack class or product family; it is not a write-up of this incident. Evidence: "We show that this workflow gives rise to implicit prompt injection: adversarial instructions embedded in automatically generated URL previews, including titles, metadata, and snippets, can introduce a system-level risk that we refer to as silent egress."
- **Technique and outcome literature (inherited from the linked entities):** [[Perez2022]] (via [[Plain text injection]]); [[Liu2024]] (via [[Plain text injection]])
<!-- literature:end -->
