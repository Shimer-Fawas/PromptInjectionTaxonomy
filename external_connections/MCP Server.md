---
type: external_connection
aliases: [Model Context Protocol server, MCP tool server, MCP, tool protocol server]
tags:
  - external-connection
grounding: established
sources: ["[[Huang2026-Context]]", "[[Yergattikar2026-Tool]]", "[[Sambo2026-Trust]]", "[[Zhang2025-Bench]]", "[[Li2026-MCPFirstLook]]", "[[Shi2026-Think]]", "[[Song2026-Aligning]]"]
---
A server that exposes tools, resources and prompts to an agent over the Model Context Protocol. It differs from [[Custom HTTP]] (an endpoint the developer wired in by hand) because the server describes itself. Its tool names, descriptions and schemas are loaded into the model's context as text, they can change after the user approved them, and several servers share one context window.

## Agent Operations
- Lists the server's tools, then calls them with model-chosen arguments.
- Feeds tool results back into the model's context.
- Re-lists tools at runtime, so a description can change after approval.

## Injection Surface
- **Tool descriptions and schemas** are instruction-bearing text that the user usually sees only in part (tool poisoning).
- **Tool results** are untrusted input, like any retrieved content.
- **Cross-server shadowing:** one server's description can change how the agent uses another server's tools.
- **Post-approval change (rug pull):** a server the user approved later alters a description.
- **Local launch:** a server started over stdio runs as a process on the host, so a server definition can carry a command (see [[Shell and Terminal]]).

## Products
Servers built with the MCP SDKs, mcp-remote, community servers from public registries, and MCP clients inside IDEs and desktop assistants (Cursor, Claude Desktop, VS Code).

<!-- literature:start -->
## Literature

**Grounding:** `established` (7 sources)

| Source | Relation | PRISMA status | Evidence (sentence from the record's abstract) |
|---|---|---|---|
| [[Huang2026-Context]] | surveys | ai_include / human:pending | — |
| [[Yergattikar2026-Tool]] | surveys | ai_needs_human / human:pending | ~ Second, we describe an interception architecture that performs real-time validation of MCP tool calls and responses, combining structural analysis with semantic intent verification to detect tool poisoning, indirect prompt injection through tool outputs, and ... |
| [[Sambo2026-Trust]] | surveys | ai_needs_human / human:pending | ~ The term is used as an MCP-specific analytical lens, not as a replacement for confused-deputy, indirect prompt-injection, control/data-plane-confusion, or transitive-authorization concepts. |
| [[Zhang2025-Bench]] | measures | ai_needs_human / human:pending | ~ MSB contributes: (1) a taxonomy of 12 attacks including name-collision, preference manipulation, prompt injections embedded in tool descriptions, out-of-scope parameter requests, user-impersonating responses, false-error escalation, tool-transfer, retrieval ... |
| [[Li2026-MCPFirstLook]] | measures | other_methods | (abstract not ingested; relation rests on the verified title and record) |
| [[Shi2026-Think]] | related | ai_needs_human / human:pending | ~ The integration of external tools has substantially expanded the capabilities of large language model (LLM) agents, but it also introduces new attack surfaces beyond prompt injection. |
| [[Song2026-Aligning]] | related | ai_include / human:pending | In this work, we propose a defense that detects prompt injection attacks by comparing tool descriptions with summaries of their corresponding code. |
<!-- literature:end -->
