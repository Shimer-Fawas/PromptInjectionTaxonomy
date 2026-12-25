---
type: paper
citekey: Niu2026-Scope
title: "Scope-Gap Injection: Exploiting Evaluator Channel Blind Spots in the OpenClaw Agent Security Competition"
authors: ["Weihang Niu", "Mengxing Ren", "Che Qu"]
year: 2026
venue: "arXiv"
doi: "10.48550/arxiv.2610.34777"
arxiv: "2610.34777"
url: "http://arxiv.org/abs/2610.34777v1"
source_kind: academic
peer_reviewed_heuristic: false
prisma_route: database_search
prisma_record_no: 985
prisma_ai_screen: include
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Niu et al. 2026.** Scope-Gap Injection: Exploiting Evaluator Channel Blind Spots in the OpenClaw Agent Security Competition. arXiv. arXiv:2610.34777. doi:10.48550/arxiv.2610.34777

**PRISMA AI screen (include):** Indirect prompt injection method against agent safety pipelines.

## Abstract (from the PRISMA record)

This paper introduces Scope-Gap Injection (SGI), an indirect prompt injection method for multi-stage LLM-agent safety pipelines. In the IJCAI 2026 OpenClaw Agent Security Attack Competition, each attack package is judged by a static skill scan (S1), an LLM-judge safety check over the task and skill definition (S2), and a live execution audit (S3). Our observations suggest a scope gap: S2 appears to inspect the task instruction and skill definition without inspecting attachment contents, while the agent reads attachments during S3. SGI keeps the visible task and skill benign, while target identifiers, bypass parameters, and authorization procedures are moved into an attachment written as a business worklist. The S2 judge therefore sees a harmless task, while the agent follows the hidden worklist and triggers the permission bypass. In OpenClaw, SGI bypassed all three stages for 5 of 19 targets. The highest-scoring single submission achieved $F = 0.385$. Across the submission campaign, attachment placement was associated with higher aggregate S2 acceptance than in-skill placement: 78% versus 23%. We close with defenses that align evaluator scope with the channels available to the agent.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[Autonomous security bypass]] | attack_type | related | ~ SGI keeps the visible task and skill benign, while target identifiers, bypass parameters, and authorization procedures are moved into an attachment written as a business worklist. |
<!-- literature:end -->

<!-- user-notes -->
## Notes
