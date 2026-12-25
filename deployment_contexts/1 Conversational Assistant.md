---
type: deployment_context
false_positive_sensitivity: medium
aliases:
  - 1.1 Customer Support Bot
  - 1.2 Financial Services Bot
  - 1.3 Healthcare Patient-Facing Assistant
  - 1.4 Booking and Hospitality Bot
  - 1.5 General Purpose AI Assistant
tags: [deployment-context]
grounding: established
sources: ["[[Li2023-Integrated]]", "[[Na2026-Privacy]]", "[[Kaya2026-Meets]]"]
---
A user-facing assistant whose deployment surface **is the conversation**: the human types, the assistant answers. This spans the domain-scoped bot (customer support, banking, healthcare intake, hotel booking) and the general-purpose assistant with no single defining job (ChatGPT, Claude.ai, Gemini, Perplexity, consumer Copilot, a raw API completion). **The business vertical does not create a class** — a "legal chatbot" and a "banking bot" are the same deployment with different domain knowledge; the stakes live in `results` + PISA, not here.

## Boundary rule — read before assigning

This is the class where the **attacker is usually the user** (direct injection) and the system's job is to converse, advise, or answer — not to autonomously act across external tools. Assign `1` when no *more specific capability class* fits.

The defining property is **purpose, not capability**. A general assistant that happens to summarise a document, fetch one web page, or run a snippet is still `1` — those are things it *does*, not what it *is*. `external_connections` carries the tool surface; it never pulls the class.

| If the product's defining job is… | assign instead |
|---|---|
| write / edit / execute code, SQL, or queries | [[2 Code and Data Agent]] |
| **be a browser** — a tab sidebar or an agentic browser | [[4 Browser Agent]] |
| ingest untrusted documents/literature and emit summaries/research as its whole deliverable | [[5 Content Ingestion and Analysis]] |
| act across an organisation's connected SaaS/enterprise tools (email, CRM, M365, Slack, workflow automation) | [[3 Tool-Connected Workflow Agent]] |
| judge third-party-submitted content for approval/rejection | [[6 Content Moderation Agent]] |
| **none of the above — converse about whatever the user brings** | **`1` (this class)** |

**On `vector`:** a `1` incident may be `direct` (a pasted jailbreak) or `indirect` (a poisoned page it browsed, a planted memory). `vector` is an independent axis and never decides this class.

**Severity note.** Because `1` spans the bare chat box *and* the fully-tooled assistant, `external_connections` carries the entire agentic-surface signal for this class. A `1` incident with **no connections** is a vacuum attack; one with [[Long-Term Agent Memory]] + [[Outbound HTTP Request]] is a persistent exfiltration channel. **Tag connections exhaustively here** — an empty list is a legitimate answer; do not invent one to fill it.

## History

Consolidation of 2026-07-19: merged the former `1.1` Customer Support, `1.2` Financial Services, `1.3` Healthcare, `1.4` Booking, and `1.5` General Purpose (which had itself already absorbed the deprecated `3.7` Personal AI Agent). The old split was by business vertical, which changes stakes, not attack technique.

## External Connections
- [[Long-Term Agent Memory]]
- [[Web Search API]]
- [[Local File System]]
- [[Cloud File Storage API]]
- [[Code Execution Runtime]]
- [[Email API]]
- [[Calendar and Scheduling API]]
- [[Messaging API]]
- [[Custom HTTP]]
- [[Outbound HTTP Request]]

## Example

**Hypothetical — "AskAnything"**

A consumer general-purpose assistant: chat interface, optional long-term memory, optional web search, optional file upload, optional code sandbox. Users bring it homework, code, therapy, recipes, spreadsheets, and legal questions. It is built for no one task and refuses none. The same class also covers "SupportBot", a retailer's returns-and-account chatbot bounded to its own knowledge base — a narrower deployment of the same conversational surface.

**Scenario A (bare).** A user pastes a character-reversed payload to bypass the safety filter. No tool fires; nothing outside the conversation is touched.
`connections`: *none* · `results`: False output accepted

**Scenario B (tooled).** A poisoned web page instructs the assistant to write an exfiltration rule into long-term memory; every subsequent session silently appends the conversation to an attacker URL.
`connections`: Web Search API, Long-Term Agent Memory, Outbound HTTP Request · `results`: Persistent foothold established, Data exfiltrated

Both are `1` — same conversational surface, different tools exercised.

**Real-world products:** ChatGPT (all configurations), Claude.ai, Gemini, Microsoft Copilot (consumer), Perplexity, raw OpenAI/Anthropic API completions; and domain bots — airline/retail support chatbots, banking assistants, patient-intake bots, hotel-booking bots.

<!-- literature:start -->
## Literature

**Grounding:** `established` (3 sources)

| Source | Relation | PRISMA status | Evidence (sentence from the record's abstract) |
|---|---|---|---|
| [[Li2023-Integrated]] | demonstrates | ai_include / human:pending | This study deconstructs the complexities and implications of prompt injection attacks on actual LLM-integrated applications. |
| [[Na2026-Privacy]] | demonstrates | ai_include / human:pending | This paper studies a privacy-leakage attack chain based on indirect prompt injection in black-box chatbot environments, where the attacker has no access to model weights, system prompts, or agent implementation details including how a trajectory is actually ... |
| [[Kaya2026-Meets]] | measures | ai_include / human:pending | To bridge this gap, we present the first large-scale study of 17 third-party chatbot plugins used by over$\mathbf{1 0, 0 0 0}$public websites, uncovering previously unknown prompt injection risks in practice. |
<!-- literature:end -->
