---
type: paper
citekey: Mavali2026-More
title: "No More, No Less: Task Alignment in Terminal Agents"
authors: ["Sina Mavali", "David Pape", "Jonathan Evertz", "Samira Abedini", "Devansh Srivastav", "Thorsten Eisenhofer", "Sahar Abdelnabi", "Lea Schönherr"]
year: 2026
venue: "arXiv"
doi: "10.48550/arxiv.2605.12233"
arxiv: "2605.12233"
url: "http://arxiv.org/abs/2605.12233v1"
source_kind: academic
peer_reviewed_heuristic: false
prisma_route: database_search
prisma_record_no: 763
prisma_ai_screen: needs_human
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Mavali et al. 2026.** No More, No Less: Task Alignment in Terminal Agents. arXiv. arXiv:2605.12233. doi:10.48550/arxiv.2605.12233

**PRISMA AI screen (needs_human):** Benchmarks agents' handling of instructions embedded in environment artifacts and evaluates prompt-injection defenses; closely related to PI.

## Abstract (from the PRISMA record)

Terminal agents are increasingly capable of executing complex, long-horizon tasks autonomously from a single user prompt. To do so, they must interpret instructions encountered in the environment (e.g., README files, code comments, stack traces) and determine their relevance to the task. This creates a fundamental challenge: relevant cues must be followed to complete a task, whereas irrelevant or misleading ones must be ignored. Existing benchmarks do not capture this ability. An agent may appear capable by blindly following all instructions, or appear robust by ignoring them altogether. We introduce TAB (Task Alignment Benchmark), a suite of 89 terminal tasks derived from Terminal-Bench 2.1. Each task is intentionally underspecified, with missing information provided as a necessary cue embedded in a natural environmental artifact, alongside a plausible but irrelevant distractor. Solving these tasks requires selectively using the cue while ignoring the distractor. Applying TAB to ten frontier agents reveals a systematic gap between task capability and task alignment. The strongest Terminal-Bench agent achieves high task completion but low task alignment on TAB. Evaluating six prompt-injection defenses further shows that suppressing distractor execution also suppresses the cues required for task completion. These results demonstrate that task-aligned agents require selective use of environmental instructions rather than blanket acceptance or rejection.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[Shell and Terminal]] | external_connection | measures | We introduce TAB (Task Alignment Benchmark), a suite of 89 terminal tasks derived from Terminal-Bench 2.1. |
<!-- literature:end -->

<!-- user-notes -->
## Notes
