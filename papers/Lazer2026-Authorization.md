---
type: paper
citekey: Lazer2026-Authorization
title: "Evaluating Authorization and Trust Boundaries in Agentic Orchestration Frameworks"
authors: ["Sahaya Jestus Lazer", "Kshitiz Aryal", "Maanak Gupta", "Elisa Bertino"]
year: 2026
venue: "arXiv"
doi: "10.48550/arxiv.2611.21259"
arxiv: "2611.21259"
url: "http://arxiv.org/abs/2611.21259v1"
source_kind: academic
peer_reviewed_heuristic: false
prisma_route: database_search
prisma_record_no: 463
prisma_ai_screen: needs_human
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Lazer et al. 2026.** Evaluating Authorization and Trust Boundaries in Agentic Orchestration Frameworks. arXiv. arXiv:2611.21259. doi:10.48550/arxiv.2611.21259

**PRISMA AI screen (needs_human):** Framework evaluation with prompt injection as one of several experiment categories.

## Abstract (from the PRISMA record)

Agentic AI systems extend large language models with tools, memory, and multi-agent collaboration, introducing security risks at orchestration boundaries. These risks depend on how identities are represented, operations are authorized, and instructions or information propagate between components. We evaluate LangChain, LangGraph, AutoGen, and OpenClaw through twelve experiments mapped to the OWASP Top 10 for Agentic Applications using a common LLM (gpt-4o-mini). The experiments cover prompt injection, unauthorized resource access and command execution, memory poisoning, and inter-agent trust and identity attacks. Adversarial inputs induced unauthorized tool invocation, while tool chaining, stale filesystem validation, encoded instructions, and inter-agent delegation exposed weaknesses in authorization across component boundaries. Memory poisoning showed that untrusted state can influence responses, a risk distinct from conventional access-control violations. In the evaluated protected configurations, explicit authorization, controlled capability assignment, filesystem containment, and execution safeguards prevented specific unauthorized operations. The findings emphasize preserving authorization and information-trust boundaries throughout agentic workflows rather than treating framework capabilities or model-level instructions as sufficient security guarantees.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[Agent-to-Agent Protocol]] | external_connection | measures | ~ The experiments cover prompt injection, unauthorized resource access and command execution, memory poisoning, and inter-agent trust and identity attacks. |
<!-- literature:end -->

<!-- user-notes -->
## Notes
