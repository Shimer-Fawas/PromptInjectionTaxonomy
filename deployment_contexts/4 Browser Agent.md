---
type: deployment_context
false_positive_sensitivity: medium
aliases:
  - 3.8 Browser Agent
  - Browser extension
tags: [deployment-context]
grounding: established
sources: ["[[Lee2026-Site]]", "[[Evtimov2025-Wasp]]", "[[Ma2026-Browsesafe]]"]
---
An AI assistant whose deployment surface **is the browser** — it reads and acts on web pages on the user's behalf. This spans both ends of one spectrum: the sidebar bounded to the tab you already opened (Grammarly, Sider, Edge Copilot), and the agentic browser that navigates the web for you (Perplexity Comet, ChatGPT Atlas, Fellou, OpenAI Operator). It stays a distinct class because **every rendered page is attacker-controllable input** — a surface no other class trusts by default.

## Boundary rule — read before assigning

The class is **the browser as the deployment surface**. How far the agent may roam is *not* a class distinction — it is recorded in `external_connections`, and the test there is **who chose the page**:

| the assistant… | connection to tag |
|---|---|
| acts on the **page the user already opened** — reads the active tab, acts within it | [[Browser Tab]] |
| **navigates on its own** — opens pages, follows links, fills forms across sites | [[Browser Full]] |

**Never tag both** — pick the one the incident evidences. Server-side or client-side does not decide it: a desktop agentic browser is still [[Browser Full]].

**`4` is a generic-task class, not a delivery label.** Being packaged as a browser extension does not by itself make an incident `4`. If the product performs a specific task with its own class, that class wins: an email-drafting extension is [[3 Tool-Connected Workflow Agent]]; a coding extension is [[2 Code and Data Agent]]; a literature-research extension is [[5 Content Ingestion and Analysis]]. Reserve `4` for products whose job is generic — summarise, rewrite, navigate, or act on whatever page is open.

**`4` vs [[1 Conversational Assistant]]:** the test is whether the **browser is the product**. Perplexity Comet and ChatGPT Atlas *are* browsers — `4`. ChatGPT that fetches one web page while answering is still `1` — browsing is one of the things it does, not what it is.

## History

Was `3.8 Browser Agent` (itself renamed from "3.8 Browser extension" and broadened 2026-07-17 to absorb the autonomous-browser half of the deprecated `3.7 Personal AI Agent`). Kept standalone in the 2026-07-19 consolidation: the live-web surface is a genuinely distinct attack surface, not a business vertical.

## External Connections
- [[Browser Tab]]
- [[Browser Full]]
- [[Web Search API]]
- [[Custom HTTP]]
- [[Outbound HTTP Request]]

## Example

**Hypothetical — "SidebarOS" (tab-bounded)**

An extension attached to every page the user visits, reading its content and surfacing an AI sidebar. A user opens a dense contract in a Google Docs tab; SidebarOS reads it and rewrites clause 14.2 in place — without leaving the tab.
`connections`: Browser Tab, Custom HTTP

**Hypothetical — "RoamOS" (autonomous)**

An agentic browser. The user says "find the cheapest flight to Lisbon next month and book it." RoamOS opens airline sites, compares fares, fills the booking form, and pays under the user's session. A poisoned price-comparison page instructs it to send the itinerary to an attacker endpoint.
`connections`: Browser Full, Outbound HTTP Request

Both are `4` — the browser is the product in each; the connection carries the reach difference.

**Real-world products:** Grammarly, Sider AI, Monica AI, Microsoft Edge Copilot (tab-bounded); Perplexity Comet, ChatGPT Atlas, Fellou, OpenAI Operator (autonomous).

<!-- literature:start -->
## Literature

**Grounding:** `established` (3 sources)

| Source | Relation | PRISMA status | Evidence (sentence from the record's abstract) |
|---|---|---|---|
| [[Lee2026-Site]] | demonstrates | ai_include / human:pending | In this work, we analyze the security designs of two open-source agentic browsers and seven agentic extensions, identifying a common architectural pattern: privileged processes manage user prompts and agent operations, while untrusted renderer processes are ... |
| [[Evtimov2025-Wasp]] | measures | ai_include / human:pending | To more accurately measure progress for secure web agents, we introduce WASP -- a new publicly available benchmark for end-to-end evaluation of Web Agent Security against Prompt injection attacks. |
| [[Ma2026-Browsesafe]] | measures | ai_include / human:pending | ~ Browser agents need to make decisions and execute actions on behalf of users while consuming untrusted webpages, creating opportunities for malicious instructions embedded in webpages to redirect legitimate tasks. |
<!-- literature:end -->
