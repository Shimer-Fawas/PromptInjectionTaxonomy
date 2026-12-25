---
type: external_connection
aliases: [A2A, Agent2Agent, inter-agent messaging, agent card, multi-agent orchestration channel]
tags:
  - external-connection
grounding: established
sources: ["[[Ferrag2026-Injections]]", "[[Paul2026-Single]]", "[[Witt2026-Camels]]", "[[Lazer2026-Authorization]]", "[[Le2026-Cross]]"]
---
A channel through which one agent discovers, addresses and delegates work to another agent that runs under a different configuration or owner, with the peer's messages entering the caller's context. It differs from [[MCP Server]] because the peer is not a passive tool: it reasons, holds session state and can send turns the caller did not ask for.

## Agent Operations
- Reads a peer's agent card (a published description of the peer's skills) and chooses a peer.
- Sends a task and receives status, clarification requests and results inside a stateful session.

## Injection Surface
- **Agent card text** is read as planning input.
- **Mid-session messages** from the peer (progress, follow-up questions) are acted on.
- **Peer results** carry untrusted content into a channel the caller treats as trusted (second-order injection).

## Products
Google's Agent2Agent protocol, ServiceNow Now Assist agent teams, orchestrator and sub-agent setups inside agent frameworks such as Google ADK.

<!-- literature:start -->
## Literature

**Grounding:** `established` (5 sources)

| Source | Relation | PRISMA status | Evidence (sentence from the record's abstract) |
|---|---|---|---|
| [[Ferrag2026-Injections]] | surveys | ai_needs_human / human:pending | ~ Representative examples include Prompt-to-SQL (P2SQL) injections and the Toxic Agent Flow exploit in GitHub’s MCP server. |
| [[Paul2026-Single]] | surveys | ai_include / human:pending | Testing all 14 vectors against a 6-agent production-representative system, we find that 67% of agents are vulnerable to at least one scope violation even with system-prompt-level guardrails, and indirect injection via tool outputs succeeds in 43% of attempts. |
| [[Witt2026-Camels]] | demonstrates | ai_include / human:pending | ~ Indirect prompt injection attacks - malicious instructions embedded in content processed by large language models - remain a major obstacle to safely deploying tool-using agents. |
| [[Lazer2026-Authorization]] | measures | ai_needs_human / human:pending | ~ The experiments cover prompt injection, unauthorized resource access and command execution, memory poisoning, and inter-agent trust and identity attacks. |
| [[Le2026-Cross]] | related | ai_include / human:pending | ~ For cybersecurity practice, the framework identifies when shared tool infrastructure can transform localized prompt-injection events into system-level risk even under direct agent-to-agent isolation. |
<!-- literature:end -->
