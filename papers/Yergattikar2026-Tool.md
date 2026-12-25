---
type: paper
citekey: Yergattikar2026-Tool
title: "Securing the Tool Layer: A Threat Taxonomy and Runtime Defense Framework for Model Context Protocol Deployments"
authors: ["Yergattikar S."]
year: 2026
venue: "Proceedings of the Annual Meeting of the Association for Computational Linguistics"
doi: "10.18653/v1/2026.acl-industry.58"
arxiv: ""
url: "https://www.scopus.com/pages/publications/105052555202?origin=resultslist"
source_kind: academic
peer_reviewed_heuristic: true
prisma_route: database_search
prisma_record_no: 1023
prisma_ai_screen: needs_human
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Yergattikar 2026.** Securing the Tool Layer: A Threat Taxonomy and Runtime Defense Framework for Model Context Protocol Deployments. Proceedings of the Annual Meeting of the Association for Computational Linguistics. doi:10.18653/v1/2026.acl-industry.58

**PRISMA AI screen (needs_human):** Taxonomy and runtime defense for MCP including indirect prompt injection through tool outputs.

## Abstract (from the PRISMA record)

The Model Context Protocol (MCP) has rapidly emerged as the dominant standard for connecting large language models to external tools, databases, and services. Yet this convenience introduces a fundamentally new attack surface that existing LLM safety measures fail to address: adversaries can now compromise AI agents not through the user prompt, but through the tools the agent trusts. We present ShieldMCP, a runtime security framework grounded in two contributions. First, we introduce a structured threat taxonomy derived from analysis of 80+ attack techniques catalogued under the SAFE-MCP initiative within the Linux Foundation’s OpenSSF, spanning 14 tactical categories adapted from the MITRE ATT CK methodology. Second, we describe an interception architecture that performs real-time validation of MCP tool calls and responses, combining structural analysis with semantic intent verification to detect tool poisoning, indirect prompt injection through tool outputs, and supply chain manipulation. In red-team evaluation across five popular LLM backends, ShieldMCP reduces attack success rates from 74% to under 9% for tool poisoning and from 47% to under 6% for indirect prompt injection via tool responses, while adding fewer than 120ms of median latency per tool call. We discuss deployment considerations, the tension between security and agent utility, and lessons applicable to any organization integrating MCP into production workflows. Our framework is categorized as an Emerging system intended for real-world deployment.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[MCP Server]] | external_connection | surveys | ~ Second, we describe an interception architecture that performs real-time validation of MCP tool calls and responses, combining structural analysis with semantic intent verification to detect tool poisoning, indirect prompt injection through tool outputs, and ... |
| [[Anthropic mcp-server-git Prompt Injection RCE — CVE-2025-68143 CVE-2025-68144 CVE-2025-68145]] | incident | related | We present ShieldMCP, a runtime security framework grounded in two contributions. |
| [[mcp-remote OS Command Injection via Malicious MCP Server — CVE-2025-6514]] | incident | related | We present ShieldMCP, a runtime security framework grounded in two contributions. |
<!-- literature:end -->

<!-- user-notes -->
## Notes
