---
type: paper
citekey: Foerster2026-Camels
title: "CaMeLs Can Use Computers Too: System-level Security for Computer Use Agents"
authors: ["Hanna Foerster", "Tom Blanchard", "Kristina Nikolić", "Ilia Shumailov", "Cheng Zhang", "Robert Mullins", "Nicolas Papernot", "Florian Tramèr", "Yiren Zhao"]
year: 2026
venue: "arXiv"
doi: "10.48550/arxiv.2601.09923"
arxiv: "2601.09923"
url: "http://arxiv.org/abs/2601.09923v3"
source_kind: academic
peer_reviewed_heuristic: false
prisma_route: database_search
prisma_record_no: 280
prisma_ai_screen: include
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Foerster et al. 2026.** CaMeLs Can Use Computers Too: System-level Security for Computer Use Agents. arXiv. arXiv:2601.09923. doi:10.48550/arxiv.2601.09923

**PRISMA AI screen (include):** Architectural defense against prompt injection for computer-use agents.

## Abstract (from the PRISMA record)

AI agents are vulnerable to prompt injection attacks, where malicious content hijacks agent behavior. Among proposed defenses, architectural isolation provides the strongest guarantees by strictly separating trusted task planning from untrusted environment observations. However, applying this design to Computer Use Agents (CUAs), which automate tasks by viewing screens and executing actions, presents a fundamental challenge. Current agents require continuous observation of UI state to determine each action, which conflicts with the isolation required for security. We resolve this tension by demonstrating that UI workflows, while dynamic, are structurally predictable. Single-shot planning, where a trusted planner emits upfront a complete branching plan covering all anticipated runtime states, provides control flow integrity guarantees against arbitrary instruction injections. We introduce NOVA (Navigating via Observation, Verification, and Action) to make this viable in the combinatorially large UI state space, where the plan can invoke a perception model to resolve runtime values such as UI coordinates. We evaluate our design on OSWorld, and retain up to 57% of the performance of frontier models while improving performance for smaller open-source models by up to 19%, demonstrating that rigorous security and utility can coexist in CUAs. Although upfront planning prevents instruction injections, we show that additional measures are needed to defend against \textbf{Branch Steering} attacks, where adversaries deceive the perception model into routing execution down attacker-preferred branches of the plan, such as redirecting the agent to a malicious website.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[Information-Flow Control and Policy Enforcement]] | prevention_methodology | proposes-defence | Although upfront planning prevents instruction injections, we show that additional measures are needed to defend against \textbf{Branch Steering} attacks, where adversaries deceive the perception model into routing execution down attacker-preferred branches ... |
<!-- literature:end -->

<!-- user-notes -->
## Notes
