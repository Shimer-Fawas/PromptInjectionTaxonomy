---
type: external_connection
aliases:
  - Asana
  - Jira
  - Linear
  - Notion
  - Trello
  - Monday.com
tags:
  - external-connection
canvas-edges: []
grounding: partial
sources: ["[[Dingeto2026-Agentredbench]]", "[[Przymus2026-BugReports]]"]
---

Cloud-based project and task management platform storing work items, sprint boards, roadmaps, and team documentation. Ticket bodies, comments, and linked documents are untrusted input — written by anyone with access to the project.

## Agent Operations
- Create, update, and close tickets
- Assign tasks and set priorities and due dates
- Read ticket descriptions and comment threads
- Generate sprint summaries and status reports
- Link and cross-reference work items
- Post automated comments and status updates on behalf of the agent
- Triage and categorize incoming issues

## Injection Surface
Ticket and comment content is the attack surface. A malicious actor who can create or comment on a ticket can embed instructions that redirect an auto-triage or PM assistant — creating fake high-priority issues, modifying estimates, or exfiltrating project roadmap content. Agents with write access are confused deputy targets: they can post comments or modify records on behalf of users without explicit authorization.

## Products
- Jira (Atlassian)
- Asana
- Linear
- Notion
- Trello
- Monday.com
- GitHub Issues
- ClickUp

## Deployed Agents
- Atlassian Rovo
- Jira AI
- Linear Asks
- Notion AI
- GitHub Copilot for Issues
- Automated sprint planning assistants
- PM copilots that summarize and triage incoming tickets

<!-- literature:start -->
## Literature

**Grounding:** `partial` (2 sources)

| Source | Relation | PRISMA status | Evidence (sentence from the record's abstract) |
|---|---|---|---|
| [[Dingeto2026-Agentredbench]] | related | ai_include / human:pending | We introduce AGENTREDBENCH, a dynamic LLM-driven redteaming benchmark of 215 subtle underspecified-authorization scenarios across 24 enterprise integrations and five attack types. |
| [[Przymus2026-BugReports]] | related | other_methods | (abstract not ingested; relation rests on the verified title and record) |
<!-- literature:end -->
