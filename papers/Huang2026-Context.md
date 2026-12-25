---
type: paper
citekey: Huang2026-Context
title: "Model Context Protocol Threat Modeling and Analysis of Vulnerabilities to Prompt Injection with Tool Poisoning"
authors: ["Huang C.", "Huang X.", "Tran N.P.", "Milani Fard A."]
year: 2026
venue: "Journal of Cybersecurity and Privacy"
doi: "10.3390/jcp6030084"
arxiv: ""
url: "https://www.scopus.com/pages/publications/105042800382?origin=resultslist"
source_kind: academic
peer_reviewed_heuristic: true
prisma_route: database_search
prisma_record_no: 741
prisma_ai_screen: include
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Huang et al. 2026.** Model Context Protocol Threat Modeling and Analysis of Vulnerabilities to Prompt Injection with Tool Poisoning. Journal of Cybersecurity and Privacy. doi:10.3390/jcp6030084

**PRISMA AI screen (include):** Threat modeling and evaluation of MCP tool poisoning as prompt injection.

## Abstract (from the PRISMA record)

The Model Context Protocol (MCP) has rapidly emerged as a universal standard for connecting AI assistants to external tools and data sources. While the MCP simplifies integration between AI applications and various services, it introduces significant security vulnerabilities, particularly on the client side. In this work, we conduct threat modelings of MCP implementations using STRIDE (Spoofing, Tampering, Repudiation, Information Disclosure, Denial of Service, Elevation of Privilege) and DREAD (Damage, Reproducibility, Exploitability, Affected Users, Discoverability) frameworks across six key components: MCP host, MCP client, LLM, MCP server, external data stores, and authorization server. This comprehensive analysis reveals tool poisoning—where malicious instructions are embedded in tool metadata—as the most prevalent and impactful client-side vulnerability. We therefore focus our empirical evaluation on this critical attack vector, providing a systematic comparison of how seven major MCP clients validate and defend against tool poisoning attacks. Our analysis reveals significant security issues with most tested clients due to insufficient static validation and parameter visibility. We propose a multi-layered defense strategy encompassing static metadata analysis, model decision path tracking, behavioral anomaly detection, and user transparency mechanisms. This research addresses a critical gap in MCP security, which has primarily focused on server-side vulnerabilities, and provides actionable recommendations and mitigation strategies for securing AI agent ecosystems.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[MCP Server]] | external_connection | surveys | — |
| [[MCP Tool Poisoning, Rug Pull and Shadowing — Invariant Labs]] | incident | related | In this work, we conduct threat modelings of MCP implementations using STRIDE (Spoofing, Tampering, Repudiation, Information Disclosure, Denial of Service, Elevation of Privilege) and DREAD (Damage, Reproducibility, Exploitability, Affected Users, ... |
<!-- literature:end -->

<!-- user-notes -->
## Notes
