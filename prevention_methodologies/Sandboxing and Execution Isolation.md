---
type: prevention_methodology
tags: [prevention-methodology]
grounding: established
sources: ["[[Joos2026-Agentbouncer]]", "[[Wu2025]]"]
---
Running code execution, tool calls, or agent actions inside an isolated environment — a container, restricted interpreter, VM, or network-isolated sandbox — so that even a fully hijacked agent cannot reach the host, other tenants, or the wider network.

**Not this:** narrowing what the agent is authorized to do rather than what it can physically reach (that is [[Least-Privilege Access Scoping]]); validating a query or command's structure before it runs at all (that is [[Structured Query and Command Validation]]).

Separate from a permissions fix because it bounds the blast radius architecturally — a compromised agent inside a sandbox still cannot escape to the host, regardless of what credentials it holds.

<!-- literature:start -->
## Literature

**Grounding:** `established` (2 sources)

| Source | Relation | PRISMA status | Evidence (sentence from the record's abstract) |
|---|---|---|---|
| [[Joos2026-Agentbouncer]] | proposes-defence | ai_needs_human / human:pending | — |
| [[Wu2025]] | proposes-defence | ai_needs_human / human:pending | ~ Large Language Models (LLMs) are susceptible to security and safety threats, such as prompt injection, prompt extraction, and harmful requests. |
<!-- literature:end -->
