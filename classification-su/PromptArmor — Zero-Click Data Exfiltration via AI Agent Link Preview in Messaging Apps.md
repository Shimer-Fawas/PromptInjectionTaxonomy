---
type: incident
date: "2026-02"
cve: "N/A"
evidence_type: "research"
source: "https://www.promptarmor.com/resources/llm-data-exfiltration-via-url-previews-(with-openclaw-example-and-test)"
tags: [incident]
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

---

## Annotation — fill in by reading the text above only. See [[Labeling Guide]].

**Priority (this is why the incident was chosen):**

### Deployment Context
[[3 Tool-Connected Workflow Agent]]

### Industry
[[Communications and Messaging]]

**Optional — fill if time allows:**

### Vector
indirect

### Attack Types Used
- [[Plain text injection]]

### External Connections
- [[Messaging API]]
-  [[Outbound HTTP Request]]

### Results
- [[Credentials stolen]]
- [[Data exfiltrated]]
## Prevention Methodologies

- [[Passive Content Rendering Restriction]]