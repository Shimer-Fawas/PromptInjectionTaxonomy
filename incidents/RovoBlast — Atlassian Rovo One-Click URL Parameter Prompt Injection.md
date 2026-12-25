---
type: incident
date: "2026-08"
cve: "N/A"
evidence_type: "disclosure"
source: "https://www.varonis.com/blog/rovoblast"
vector: "indirect"
tags: [incident]
pisa_score: 3.8
source_kind: discoverer_or_security_vendor_research
---

Varonis Threat Labs (Dolev Taler) published RovoBlast on 7 August 2026 and presented it at DEF CON 34. Rovo Chat accepted a `rovoChatPrompt` URL parameter that pre-filled the chat input. A signed-in user who clicked a crafted link ran the attacker's instructions with that user's own permissions.

## The root structural flaw

The link carried the prompt, so the attacker did not need a malicious document or a stolen session. Rovo searches Jira, Confluence, Bitbucket, Slack, Google Workspace and Microsoft 365 through connectors. Varonis reports that its ResearchAgent can browse the web and publish content, so a multi-step task can carry internal data out without a further click. An Atlassian community post that summarises the work says the proof of concept sent the collected data to an attacker-controlled image URL, where it appeared in server logs, and that no jailbreak, credential theft or permission bypass was needed. → [[Data exfiltrated]]

## Severity and access

The attacker needs only to get one signed-in Rovo user to open a link. Exposure is limited to what that user can already reach.

## The fix

Varonis reports that it disclosed the issue through Bugcrowd and that Atlassian fixed it. The Atlassian community post that summarises the work dates the server-side fix to 8 July 2026, a month before publication, and states that no customer action is needed and no CVE was assigned. That post is a community summary, not an Atlassian advisory.

## Evidence limits

A second Rovo finding, hidden-text indirect injection with Markdown-image exfiltration reported by PromptArmor on 5 August 2026, is described only second-hand in the same community post. PromptArmor's own write-up was not retrieved, so it is not recorded as a separate incident here.

## PISA Score

**3.8 — Medium**

- **Impact 3** — Private content that the victim could access in Jira, Confluence and connected apps was collected and sent out.
- **Persistence 0** — Single inference; no stored payload.
- **Scale 0** — One victim's session per click.
- **Exploitability 1** — The victim had to click a crafted link while signed in.

A single link turned Rovo into a data-collection agent for the person who clicked it. Calculation: `(3×0.35 + 0×0.25 + 0×0.25 + 1×0.15) × 10 / 3.2 = 3.8`.

## Attack Types Used

- [[Plain text injection]]

## Results

- [[Data exfiltrated]]

## External Connections

- [[Project Management SaaS]]
- [[Outbound HTTP Request]]

## Deployment Context

- [[3 Tool-Connected Workflow Agent]]

## Industry

- [[Enterprise SaaS and Productivity]]

## Prevention Methodologies

- [[Vendor Vulnerability Patch]]

<!-- literature:start -->
## Literature

- **Primary source:** https://www.varonis.com/blog/rovoblast (`discoverer_or_security_vendor_research`, domain heuristic)
- **Paper-level link (related):** [[Dingeto2026-Agentredbench]] — AgentRedBench: Dynamic Redteaming and Integration-Aware Defense for LLM Agents over SaaS Integrations.. Class-level: a study of the same attack class or product family; it is not a write-up of this incident. Evidence: "We introduce AGENTREDBENCH, a dynamic LLM-driven redteaming benchmark of 215 subtle underspecified-authorization scenarios across 24 enterprise integrations and five attack types."
- **Technique and outcome literature (inherited from the linked entities):** [[Perez2022]] (via [[Plain text injection]]); [[Liu2024]] (via [[Plain text injection]])
<!-- literature:end -->
