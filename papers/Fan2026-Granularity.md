---
type: paper
citekey: Fan2026-Granularity
title: "The Granularity Mismatch in Agent Security: Argument-Level Provenance Solves Enforcement and Isolates the LLM Reasoning Bottleneck"
authors: ["Linfeng Fan", "Ziwei Li", "Yuan Tian", "Yichen Wang", "Rongsheng Li", "Xiong Wang"]
year: 2026
venue: "arXiv"
doi: "10.48550/arxiv.2605.11039"
arxiv: "2605.11039"
url: "http://arxiv.org/abs/2605.11039v1"
source_kind: academic
peer_reviewed_heuristic: false
prisma_route: database_search
prisma_record_no: 1142
prisma_ai_screen: include
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Fan et al. 2026.** The Granularity Mismatch in Agent Security: Argument-Level Provenance Solves Enforcement and Isolates the LLM Reasoning Bottleneck. arXiv. arXiv:2605.11039. doi:10.48550/arxiv.2605.11039

**PRISMA AI screen (include):** Runtime defense for indirect prompt injection.

## Abstract (from the PRISMA record)

Tool-using LLM agents must act on untrusted webpages, emails, files, and API outputs while issuing privileged tool calls. Existing defenses often mediate trust at the granularity of an entire tool invocation, forcing a brittle choice in mixed-trust workflows: allow external content to influence a call and risk hijacked destinations or commands, or quarantine the call and block benign retrieval-then-act behavior. The key observation behind this paper is that indirect prompt injection becomes dangerous not when untrusted content appears in context, but when it determines an authority-bearing argument. We present \textsc{PACT} (\emph{Provenance-Aware Capability Contracts}), a runtime monitor that assigns semantic roles to tool arguments, tracks value provenance across replanning steps, and checks whether each argument's origin satisfies its role-specific trust contract. Under oracle provenance, \textsc{PACT} achieves 100\% utility and 100\% security on mixed-trust diagnostic suites, while flat invocation-level monitors incur false positives or false negatives. In full AgentDojo deployments across five models, \textsc{PACT} reaches 100\% security on the three strongest models while recovering 38.1--46.4\% utility, 8--16 percentage points above CaMeL at the same security level. Ablations show that both semantic roles and cross-step provenance are necessary. \textsc{PACT} reframes agent security as authority binding, and isolates the remaining deployment bottleneck to provenance inference and contract synthesis.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[Information-Flow Control and Policy Enforcement]] | prevention_methodology | proposes-defence | The key observation behind this paper is that indirect prompt injection becomes dangerous not when untrusted content appears in context, but when it determines an authority-bearing argument. |
<!-- literature:end -->

<!-- user-notes -->
## Notes
