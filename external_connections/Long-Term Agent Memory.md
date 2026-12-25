---
type: external_connection
aliases:
  - persistent memory
  - cross-session memory
  - agent memory store
  - conversation persistence
tags:
  - external-connection
canvas-edges: []
grounding: established
sources: ["[[Miers2026-Long]]", "[[Dash2026-Untrusted]]"]
---
A persistent store that retains facts, user preferences, prior conversation summaries, and learned context across separate sessions. Written at session end, read at session start — making any injected content survive indefinitely until explicitly cleared.

## Agent Operations
- Store user facts, instructions, and preferences between conversations
- Retrieve relevant memories to augment the system prompt at session start
- Update or override previously stored beliefs and context
- Summarize and compress long conversations for future retrieval
- Surface prior context for personalization and task continuity

## Injection Surface
Any content the agent chooses to memorize is the attack surface. An attacker who causes the agent to store a false or malicious memory — via a poisoned document, a crafted user message, or a compromised retrieved result — achieves persistence: the injected instruction is re-injected into every subsequent session's context, effectively acting as a persistent system prompt override that survives session resets.

## Products
- mem0
- Zep
- MemGPT / OpenMemGPT
- LangChain ConversationSummaryBufferMemory
- Custom vector stores used as memory backends
- Redis with TTL-based memory

## Deployed Agents
- ChatGPT memory feature
- Claude Projects memory
- Character AI persistent persona
- Personal assistant agents that learn user preferences
- Long-running autonomous agents with cross-session task continuity

<!-- literature:start -->
## Literature

**Grounding:** `established` (2 sources)

| Source | Relation | PRISMA status | Evidence (sentence from the record's abstract) |
|---|---|---|---|
| [[Miers2026-Long]] | demonstrates | ai_include / human:pending | ~ In traditional chatbots, such attacks are confined to a single session because state memory is not preserved across conversations. |
| [[Dash2026-Untrusted]] | measures | ai_needs_human / human:pending | We present a systematic study of memory poisoning in LLM-based agents. |
<!-- literature:end -->
