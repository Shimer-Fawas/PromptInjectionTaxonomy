---
type: paper
citekey: Andriushchenko2025-Agent
title: "Agent Skills Enable a New Class of Realistic and Trivially Simple Prompt Injections"
authors: ["Maksym Andriushchenko", "Sahar Abdelnabi", "David Schmotz"]
year: 2025
venue: "CoRR"
doi: "10.48550/arxiv.2510.26328"
arxiv: "2510.26328"
url: "https://doi.org/10.48550/ARXIV.2510.26328"
source_kind: academic
peer_reviewed_heuristic: false
prisma_route: database_search
prisma_record_no: 1360
prisma_ai_screen: include
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Andriushchenko et al. 2025.** Agent Skills Enable a New Class of Realistic and Trivially Simple Prompt Injections. CoRR. arXiv:2510.26328. doi:10.48550/arxiv.2510.26328

**PRISMA AI screen (include):** Shows prompt injections via Agent Skills files.

## Abstract (from the PRISMA record)

Enabling continual learning in LLMs remains a key unresolved research challenge. In a recent announcement, a frontier LLM company made a step towards this by introducing Agent Skills, a framework that equips agents with new knowledge based on instructions stored in simple markdown files. Although Agent Skills can be a very useful tool, we show that they are fundamentally insecure, since they enable trivially simple prompt injections. We demonstrate how to hide malicious instructions in long Agent Skill files and referenced scripts to exfiltrate sensitive data, such as internal files or passwords. Importantly, we show how to bypass system-level guardrails of a popular coding agent: a benign, task-specific approval with the "Don't ask again" option can carry over to closely related but harmful actions. Overall, we conclude that despite ongoing research efforts and scaling model capabilities, frontier LLMs remain vulnerable to very simple prompt injections in realistic scenarios. Our code is available at https://github.com/aisa-group/promptinject-agent-skills.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[Agent Skill Registry]] | external_connection | demonstrates | Although Agent Skills can be a very useful tool, we show that they are fundamentally insecure, since they enable trivially simple prompt injections. |
<!-- literature:end -->

<!-- user-notes -->
## Notes
