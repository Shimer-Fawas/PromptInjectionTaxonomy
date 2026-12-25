---
type: paper
citekey: Huang2026-Assisted
title: "Are AI-assisted Development Tools Immune to Prompt Injection?"
authors: ["Charoes Huang", "Xin Huang", "Amin Milani Fard"]
year: 2026
venue: "CoRR"
doi: "10.48550/arxiv.2603.21642"
arxiv: "2603.21642"
url: "https://doi.org/10.48550/ARXIV.2603.21642"
source_kind: academic
peer_reviewed_heuristic: false
prisma_route: database_search
prisma_record_no: 180
prisma_ai_screen: include
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Huang et al. 2026.** Are AI-assisted Development Tools Immune to Prompt Injection?. CoRR. arXiv:2603.21642. doi:10.48550/arxiv.2603.21642

**PRISMA AI screen (include):** Empirical analysis of prompt injection via tool poisoning in MCP clients.

## Abstract (from the PRISMA record)

Prompt injection is listed as the number-one vulnerability class in the OWASP Top 10 for LLM Applications that can subvert LLM guardrails, disclose sensitive data, and trigger unauthorized tool use. Developers are rapidly adopting AI-assisted development tools built on the Model Context Protocol (MCP). However, their convenience comes with security risks, especially prompt-injection attacks delivered via tool-poisoning vectors. While prior research has studied prompt injection in LLMs, the security posture of real-world MCP clients remains underexplored. We present the first empirical analysis of prompt injection with the tool-poisoning vulnerability across seven widely used MCP clients: Claude Desktop, Claude Code, Cursor, Cline, Continue, Gemini CLI, and Langflow. We identify their detection and mitigation mechanisms, as well as the coverage of security features, including static validation, parameter visibility, injection detection, user warnings, execution sandboxing, and audit logging. Our evaluation reveals significant disparities. While some clients, such as Claude Desktop, implement strong guardrails, others, such as Cursor, exhibit high susceptibility to cross-tool poisoning, hidden parameter exploitation, and unauthorized tool invocation. We further provide actionable guidance for MCP implementers and the software engineering community seeking to build secure AI-assisted development workflows.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[mcp-remote OS Command Injection via Malicious MCP Server — CVE-2025-6514]] | incident | related | We present the first empirical analysis of prompt injection with the tool-poisoning vulnerability across seven widely used MCP clients: Claude Desktop, Claude Code, Cursor, Cline, Continue, Gemini CLI, and Langflow. |
<!-- literature:end -->

<!-- user-notes -->
## Notes
