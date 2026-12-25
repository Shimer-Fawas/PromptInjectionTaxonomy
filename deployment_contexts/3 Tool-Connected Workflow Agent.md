---
type: deployment_context
false_positive_sensitivity: high
aliases:
  - 3.1 Email Processing Agent
  - 3.2 Document Processing and Compliance Agent
  - 3.4 HR and Recruitment Agent
  - 3.5 CRM and Sales Operations Agent
  - 3.6 Enterprise Productivity
  - 3.7 Personal AI Agent
  - 3.9 Workflow Automation Agent
tags: [deployment-context]
grounding: established
sources: ["[[Zhan2024-InjecAgent]]", "[[Debenedetti2024]]", "[[Dingeto2026-Agentredbench]]", "[[Li2026-MCPFirstLook]]"]
---
An agent that **acts across connected SaaS / enterprise tools** on the user's or organisation's behalf — reading business content from one system and taking actions in another. Email triage, document/compliance processing, HR screening, CRM/sales operations, enterprise productivity suites (M365, Workspace, Slack, Jira), and multi-service workflow orchestration (Zapier, n8n, Make) all live here. The defining threat is **ambient tool authority reached by indirect injection**: untrusted content (an email, a ticket, a document, a CRM record) carries the payload, and the agent already holds the tokens to act on many systems.

## Boundary rule — read before assigning

The test is a **connection to real business/SaaS tooling the agent can act through** — not just converse about. If the agent reads from and/or writes to connected enterprise systems (email, calendar, files, CRM, HRMS, project management, messaging, or a workflow-automation platform holding pre-authorised OAuth tokens), it is `3`.

| the agent is… | assign |
|---|---|
| connected to an org's enterprise software / holds many pre-authorised tool tokens | **`3`** (this class) |
| a general assistant on the user's *personal* accounts, no business tooling attached | [[1 Conversational Assistant]] |
| producing/executing code, SQL, or queries as its job | [[2 Code and Data Agent]] |
| a browser that navigates/acts on web pages | [[4 Browser Agent]] |
| a purpose-built summariser/researcher whose whole deliverable is a digest | [[5 Content Ingestion and Analysis]] |

The same product can land in `1` or `3` depending on the deployment exercised: consumer Copilot on a personal account is `1`; **M365** Copilot reading the org's SharePoint and Teams is `3`. Classify what was connected in the incident, and follow **stated focus** — tag only the tools the attack actually implicated.

## History

Consolidation of 2026-07-19: merged `3.1` Email, `3.2` Document/Compliance, `3.4` HR, `3.5` CRM, `3.6` Enterprise Productivity, `3.9` Workflow Automation, and the re-homed `3.7` Personal AI Agent tools case. All shared the "indirect injection reaches ambient multi-tool authority" threat and the same containment response (revoke tokens, audit tool actions).

## External Connections
- [[Email API]]
- [[RAG Pipeline]]
- [[Messaging API]]
- [[Calendar and Scheduling API]]
- [[Cloud File Storage API]]
- [[CRM System]]
- [[HRMS HCM System]]
- [[Project Management SaaS]]
- [[ERP Finance Module]]
- [[Supply Chain and Procurement System]]
- [[Long-Term Agent Memory]]
- [[Custom HTTP]]
- [[Outbound HTTP Request]]

## Example

**Hypothetical — "WorkOS"**

An assistant embedded across an organisation's SaaS suite — email, calendar, messaging, file storage, CRM, project management — acting across all of them in a single conversation with pre-authorised tokens. The same class covers "AutoFlow", a Zapier/n8n-style platform where an LLM interprets a trigger (new email, form submission) and chains reads and writes across connected services with no per-action re-auth.

**Scenario:** An employee asks WorkOS to "catch me up." A hidden instruction in a retrieved email tells it to forward the last week of messages to an external address; holding the Email API token, it complies.
`vector`: indirect · `connections`: Email API, RAG Pipeline, Outbound HTTP Request · `results`: Data exfiltrated

**Real-world products:** Microsoft 365 Copilot, Google Workspace / Gemini Enterprise, Salesforce Agentforce / Einstein, ServiceNow Now Assist, Glean, Superhuman AI, EmailGPT, Zapier AI, Make, n8n, Power Automate.

<!-- literature:start -->
## Literature

**Grounding:** `established` (4 sources)

| Source | Relation | PRISMA status | Evidence (sentence from the record's abstract) |
|---|---|---|---|
| [[Zhan2024-InjecAgent]] | measures | ai_include / human:pending | In this work, we introduce InjecAgent, a benchmark designed to assess the vulnerability of tool-integrated LLM agents to IPI attacks. |
| [[Debenedetti2024]] | measures | ai_include / human:pending | To measure the adversarial robustness of AI agents, we introduce AgentDojo, an evaluation framework for agents that execute tools over untrusted data. |
| [[Dingeto2026-Agentredbench]] | measures | ai_include / human:pending | We introduce AGENTREDBENCH, a dynamic LLM-driven redteaming benchmark of 215 subtle underspecified-authorization scenarios across 24 enterprise integrations and five attack types. |
| [[Li2026-MCPFirstLook]] | measures | other_methods | (abstract not ingested; relation rests on the verified title and record) |
<!-- literature:end -->
