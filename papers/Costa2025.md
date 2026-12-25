---
type: paper
citekey: Costa2025
title: "Securing AI Agents with Information-Flow Control"
authors: ["Manuel Costa", "Boris Köpf", "Aashish Kolluri", "Andrew Paverd", "Mark Russinovich", "Ahmed Salem", "Shruti Tople", "Lukas Wutschitz", "Santiago Zanella-Béguelin"]
year: 2025
venue: "arXiv"
doi: "10.48550/arxiv.2505.23643"
arxiv: "2505.23643"
url: "http://arxiv.org/abs/2505.23643v2"
source_kind: academic
peer_reviewed_heuristic: false
prisma_route: database_search
prisma_record_no: 1688
prisma_ai_screen: needs_human
prisma_human_decision: pending
in_references_bib: true
tags: [paper]
---
<!-- literature:start -->
**Costa et al. 2025.** Securing AI Agents with Information-Flow Control. arXiv. arXiv:2505.23643. doi:10.48550/arxiv.2505.23643

**PRISMA AI screen (needs_human):** Information-flow control to secure agents against prompt injection, evaluated on AgentDojo.

## Abstract (from the PRISMA record)

As AI agents become increasingly autonomous and capable, ensuring their security against vulnerabilities such as prompt injection becomes critical. This paper explores the use of information-flow control (IFC) to provide security guarantees for AI agents. We present a formal model to reason about the security and expressiveness of agent planners. Using this model, we characterize the class of properties enforceable by dynamic taint-tracking and construct a taxonomy of tasks to evaluate security and utility trade-offs of planner designs. Informed by this exploration, we present Fides, a planner that tracks confidentiality and integrity labels, deterministically enforces security policies, and introduces novel primitives for selectively hiding information. Its evaluation in AgentDojo demonstrates that this approach enables us to complete a broad range of tasks with security guarantees. A tutorial to walk readers through the the concepts introduced in the paper can be found at https://github.com/microsoft/fides

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[Information-Flow Control and Policy Enforcement]] | prevention_methodology | proposes-defence | ~ As AI agents become increasingly autonomous and capable, ensuring their security against vulnerabilities such as prompt injection becomes critical. |
| [[Least-Privilege Access Scoping]] | prevention_methodology | proposes-defence | ~ As AI agents become increasingly autonomous and capable, ensuring their security against vulnerabilities such as prompt injection becomes critical. |
<!-- literature:end -->

<!-- user-notes -->
## Notes
