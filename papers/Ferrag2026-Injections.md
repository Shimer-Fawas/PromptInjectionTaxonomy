---
type: paper
citekey: Ferrag2026-Injections
title: "From prompt injections to protocol exploits: Threats in LLM-powered AI agents workflows"
authors: ["Ferrag M.A.", "Tihanyi N.", "Hamouda D.", "Maglaras L.", "Lakas A.", "Debbah M."]
year: 2026
venue: "ICT Express"
doi: "10.1016/j.icte.2025.12.001"
arxiv: "2506.23260"
url: "https://www.scopus.com/pages/publications/105025142858?origin=resultslist"
source_kind: academic
peer_reviewed_heuristic: true
prisma_route: database_search
prisma_record_no: 528
prisma_ai_screen: needs_human
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Ferrag et al. 2026.** From prompt injections to protocol exploits: Threats in LLM-powered AI agents workflows. ICT Express. arXiv:2506.23260. doi:10.1016/j.icte.2025.12.001

**PRISMA AI screen (needs_human):** Survey and taxonomy of agent threats including input manipulation and prompt injection; PI is a central category.

## Abstract (from the PRISMA record)

Autonomous AI agents powered by large language models (LLMs) with structured function-calling interfaces have greatly expanded capabilities for real-time data retrieval, computation, and multi-step orchestration. However, the rapid growth of plugins, connectors, and inter-agent protocols has outpaced security practices, leading to brittle integrations — plugin APIs and protocol adapters that rely on ad-hoc authentication, inconsistent schemas, and weak validation — making them vulnerable to failures and exploitation. This survey introduces a unified end-to-end threat model for LLM-agent ecosystems, spanning host-to-tool and agent-to-agent communications, and catalogs over thirty attack techniques across Input Manipulation, Model Compromise, System and Privacy Attacks, and Protocol Vulnerabilities. For each category, we provide a formal mathematical formulation of the underlying threat model, defining attacker capabilities, objectives, and affected layers to enable systematic analysis. Representative examples include Prompt-to-SQL (P2SQL) injections and the Toxic Agent Flow exploit in GitHub’s MCP server. For each category, we assess feasibility, review defenses, and outline mitigation strategies such as dynamic trust management, cryptographic provenance tracking, and sandboxed agentic interfaces. The framework was validated through expert review and cross-mapping with real-world incidents and public vulnerability repositories (e.g., CVE, NIST NVD) to ensure practical relevance. Compared to prior surveys, this work provides the first integrated taxonomy bridging input-level exploits and protocol-layer vulnerabilities in LLM-agent ecosystems while introducing formal system definitions for each threat class. Ultimately, it offers actionable insights for securing next-generation AI agents through layered defense and continuous verification. Our work provides a comprehensive reference to guide the design of secure and resilient LLM-agent workflows.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[Agent-to-Agent Protocol]] | external_connection | surveys | ~ Representative examples include Prompt-to-SQL (P2SQL) injections and the Toxic Agent Flow exploit in GitHub’s MCP server. |
| [[A2A Agent Card Poisoning — Keysight]] | incident | related | Compared to prior surveys, this work provides the first integrated taxonomy bridging input-level exploits and protocol-layer vulnerabilities in LLM-agent ecosystems while introducing formal system definitions for each threat class. |
| [[A2A Agent Session Smuggling — Unit 42 Proof of Concept]] | incident | related | Compared to prior surveys, this work provides the first integrated taxonomy bridging input-level exploits and protocol-layer vulnerabilities in LLM-agent ecosystems while introducing formal system definitions for each threat class. |
<!-- literature:end -->

<!-- user-notes -->
## Notes
