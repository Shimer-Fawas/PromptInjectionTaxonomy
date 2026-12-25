---
type: paper
citekey: Sambo2026-Trust
title: "Trust inversion and its exploitation: A threat model of the Model Context Protocol for agentic AI"
authors: ["Sambo M.Q.A.", "Yusuf A.", "Nwokoro I.", "Sadiq A.U.", "Yisa V.L."]
year: 2026
venue: "Journal of the Nigerian Society of Physical Sciences"
doi: "10.46481/jnsps.2026.3748"
arxiv: ""
url: "https://www.scopus.com/pages/publications/105051173132?origin=resultslist"
source_kind: academic
peer_reviewed_heuristic: true
prisma_route: database_search
prisma_record_no: 1202
prisma_ai_screen: needs_human
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Sambo et al. 2026.** Trust inversion and its exploitation: A threat model of the Model Context Protocol for agentic AI. Journal of the Nigerian Society of Physical Sciences. doi:10.46481/jnsps.2026.3748

**PRISMA AI screen (needs_human):** MCP threat model; indirect prompt injection is a related concept, relation to PI unclear.

## Abstract (from the PRISMA record)

The Model Context Protocol (MCP) standardizes connections between large language model applications and external tools and data. Its capability negotiation, dynamic discovery, insertion of tool results into model context, and server-initiated sampling create composition risks when server-originated artefacts influence actions executed under client authority. We define trust inversion as a condition in which an artefact crossing from a less-trusted MCP component into the client decision context is interpreted as operational authority without provenance-bound policy re-evaluation. The term is used as an MCP-specific analytical lens, not as a replacement for confused-deputy, indirect prompt-injection, control/data-plane-confusion, or transitive-authorization concepts. We construct an architecture-level threat model using three deployment profiles---local stdio, remote Streamable HTTP, and multi-server---together with STRIDE classification, explicit assets and security objectives, and a five-by-five likelihood--impact matrix. Publicly documented demonstrations, guidance-based attack classes, and an implementation CVE are coded by actor, preconditions, attack path, affected layer, violated property, and candidate controls. The analysis groups risks into descriptor and capability drift, cross-tool trust propagation, and sampling-mediated server influence, while separating protocol, ecosystem, implementation, and deployment weaknesses. We propose immediately deployable controls, including transport authentication, least privilege, trust-zone separation, schema validation, sandboxing, and audit logging, and distinguish them from extensions requiring standardization, including signed capability manifests and re-attestation. The resulting checklist is a threat-modelling aid; its mitigation effectiveness remains to be established through prototype implementation, red-team testing, and deployment-specific evaluation.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[MCP Server]] | external_connection | surveys | ~ The term is used as an MCP-specific analytical lens, not as a replacement for confused-deputy, indirect prompt-injection, control/data-plane-confusion, or transitive-authorization concepts. |
<!-- literature:end -->

<!-- user-notes -->
## Notes
