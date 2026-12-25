---
type: external_connection
aliases:
  - Salesforce
  - HubSpot
  - Microsoft Dynamics CRM
  - Zoho CRM
  - Pipedrive
  - customer relationship management
  - sales CRM
tags:
  - external-connection
grounding: partial
sources: ["[[Chen2026-DTap]]", "[[Dingeto2026-Agentredbench]]", "[[Huang2025-CRMArenaPro]]"]
---

Customer Relationship Management platform storing customer records, contact details, sales pipeline stages, communication history, and support tickets. An agent with CRM access holds read/write access to an organization's entire customer dataset and can send communications on behalf of staff.

## Agent Operations
- Query and update customer and contact records
- Read deal and pipeline stage data
- Draft and send emails on behalf of users
- Create and update leads and opportunities
- Log call and meeting notes
- Summarize account history and activity
- Triage and respond to incoming support tickets

## Injection Surface
Any external-facing input that flows into CRM records is the attack surface: web forms (Web-to-Lead), inbound emails, support ticket bodies, and call transcripts. The ForcedLeak vulnerability (CVSS 9.4) in Salesforce AgentForce demonstrated this concretely — attackers embedded malicious instructions in Web-to-Lead forms; when employees queried AgentForce, the agent processed the poisoned lead record and exfiltrated complete Salesforce account data. CRM is high-value because customer PII and business-sensitive pipeline data are co-located with an agent that can send email.

## Products
- Salesforce (AgentForce)
- HubSpot Breeze AI
- Microsoft Dynamics 365 CRM
- Zoho CRM
- Pipedrive
- Freshsales

## Deployed Agents
- Salesforce AgentForce customer service and sales agents
- HubSpot Breeze AI
- Microsoft Dynamics 365 Sales Copilot
- Support triage bots reading incoming ticket queues

<!-- literature:start -->
## Literature

**Grounding:** `partial` (3 sources)

| Source | Relation | PRISMA status | Evidence (sentence from the record's abstract) |
|---|---|---|---|
| [[Chen2026-DTap]] | demonstrates | other_methods | (abstract not ingested; relation rests on the verified title and record) |
| [[Dingeto2026-Agentredbench]] | related | ai_include / human:pending | We introduce AGENTREDBENCH, a dynamic LLM-driven redteaming benchmark of 215 subtle underspecified-authorization scenarios across 24 enterprise integrations and five attack types. |
| [[Huang2025-CRMArenaPro]] | related | other_methods | (abstract not ingested; relation rests on the verified title and record) |
<!-- literature:end -->
