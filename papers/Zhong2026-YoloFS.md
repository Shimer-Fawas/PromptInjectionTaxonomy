---
type: paper
citekey: Zhong2026-YoloFS
title: "Don't Let AI Agents YOLO Your Files: Information and Control in Agent-Native Filesystems"
authors: ["Shawn (Wanxiang) Zhong", "Junxuan Liao", "Andrea C. Arpaci-Dusseau", "Remzi H. Arpaci-Dusseau", "Jing Liu", "Mai Zheng"]
year: 2026
venue: "arXiv preprint"
doi: ""
arxiv: "2604.13536"
url: "https://arxiv.org/abs/2604.13536"
source_kind: academic
peer_reviewed_heuristic: false
prisma_route: other_methods
prisma_record_no: ""
prisma_ai_screen: ""
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Zhong et al. 2026.** Don't Let AI Agents YOLO Your Files: Information and Control in Agent-Native Filesystems. arXiv preprint. arXiv:2604.13536.

**Provenance:** Title and authors read from the arXiv page on 2026-12-09 through a fetch summary of the abstract; Analyses 290 public reports of coding agents misusing filesystem access; 21 are prompt injection and the rest are agent mistakes, ignored instructions and weak guardrails. Describes agents routing around denied reads and writes (cat, shell redirect, rm). Relevant to Autonomous security bypass and Local File System only through that non-injection portion. Not in the PRISMA corpus (found by targeted search after the phrase query missed it), so not screened. Abstract not ingested.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[Autonomous security bypass]] | attack_type | related | (abstract not ingested; relation rests on the verified title and record) |
| [[Local File System]] | external_connection | related | (abstract not ingested; relation rests on the verified title and record) |
| [[Ona Security — Claude Code Autonomous Denylist and Sandbox Bypass via procfs Path Alias]] | incident | related | — |
<!-- literature:end -->

<!-- user-notes -->
## Notes
