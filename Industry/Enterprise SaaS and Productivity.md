---
type: industry
aliases: [Enterprise SaaS, Productivity, Collaboration, Enterprise]
tags: [industry]
grounding: established
sources: ["[[EchoLeak]]", "[[Balashov2025-Multi]]", "[[Dingeto2026-Agentredbench]]"]
---
LLM features embedded in enterprise SaaS and workplace productivity suites — CRM, ITSM, workspace/collaboration, enterprise search and knowledge assistants operating over an organisation's internal corpus and pre-authorised tool tokens.

## Sector profile
- **Characteristic data:** internal business records, employee/customer data, tenant-scoped documents, OAuth tokens to many connected apps.
- **Regulatory regime:** GDPR/data-residency plus per-tenant contractual obligations; sector rules inherited from the customer.
- **Distinctive stakes:** ambient authority — a single agent holds standing access across the whole suite, so one injection reaches broad internal data.

## Boundary rule — read before assigning
Use when the deployment is an enterprise tool acting over org tooling: Salesforce Agentforce, ServiceNow Now Assist, Notion AI, M365 Copilot / Google Workspace assistants, AWS Q Business, enterprise search. Distinguish from [[Communications and Messaging]] (which is specifically inbox/messaging) and from [[Cross-Industry]] (consumer Copilot on a personal account is cross-industry; the same Copilot on the org's SharePoint is this).

<!-- literature:start -->
## Literature

**Grounding:** `established` (3 sources)

| Source | Relation | PRISMA status | Evidence (sentence from the record's abstract) |
|---|---|---|---|
| [[EchoLeak]] | demonstrates | ai_include / human:pending | This paper presents an in-depth case study of EchoLeak (CVE-2025-32711), a zero-click prompt injection vulnerability in Microsoft 365 Copilot that enabled remote, unauthenticated data exfiltration via a single crafted email. |
| [[Balashov2025-Multi]] | demonstrates | ai_needs_human / human:pending | In this paper, we present a comprehensive study of multi-stage prompt inference attacks in an enterprise LLM context. |
| [[Dingeto2026-Agentredbench]] | measures | ai_include / human:pending | We introduce AGENTREDBENCH, a dynamic LLM-driven redteaming benchmark of 215 subtle underspecified-authorization scenarios across 24 enterprise integrations and five attack types. |
<!-- literature:end -->
