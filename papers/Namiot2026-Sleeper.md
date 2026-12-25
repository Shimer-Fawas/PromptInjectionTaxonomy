---
type: paper
citekey: Namiot2026-Sleeper
title: "Sleeper Channels and Provenance Gates: Persistent Prompt Injection in Always-on Autonomous AI Agents"
authors: ["Dmitry Namiot", "Narek Maloyan"]
year: 2026
venue: "CoRR"
doi: "10.48550/arxiv.2605.13471"
arxiv: "2605.13471"
url: "https://doi.org/10.48550/ARXIV.2605.13471"
source_kind: academic
peer_reviewed_heuristic: false
prisma_route: database_search
prisma_record_no: 1074
prisma_ai_screen: include
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Namiot and Maloyan 2026.** Sleeper Channels and Provenance Gates: Persistent Prompt Injection in Always-on Autonomous AI Agents. CoRR. arXiv:2605.13471. doi:10.48550/arxiv.2605.13471

**PRISMA AI screen (include):** Persistent prompt injection in always-on agents.

## Abstract (from the PRISMA record)

Always-on AI agents (OpenClaw, Hermes Agent) run as a single persistent process under the owner's identity, folding messaging, memory, self-authored skills, scheduling, and shell into one authority boundary. This configuration opens what we call \emph{sleeper channels}: an untrusted input to one surface persists as a memory, skill, scheduled job, or filesystem patch, then fires later through a different surface with no attacker present. Two independent axes define the class: persistence substrate and firing-separation. We walk a confused-deputy cron attack end-to-end through OpenClaw at a pinned commit. The defense is tiered (D1, D2, D3), and D2 carries a soundness theorem against seven named deployment invariants. D2 keys on a canonical action-instance digest with one-shot owner attestations, defeating paraphrase laundering, multi-input grant reuse, and replay. A companion artifact ships the gate, a static audit over the vendored source, and a runtime adapter realising five of the ten mediation hooks (H1, H2, H3, H6, H9) around the cron path (42 tests, Node~$\geq{}20$, at \href{https://github.com/maloyan/sleeper-channels}{github.com/maloyan/sleeper-channels}). Empirical evaluation is preregistered as follow-on.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[Delayed trigger planting]] | attack_type | demonstrates | ~ Always-on AI agents (OpenClaw, Hermes Agent) run as a single persistent process under the owner's identity, folding messaging, memory, self-authored skills, scheduling, and shell into one authority boundary. |
| [[Persistent foothold established]] | result | demonstrates | ~ Always-on AI agents (OpenClaw, Hermes Agent) run as a single persistent process under the owner's identity, folding messaging, memory, self-authored skills, scheduling, and shell into one authority boundary. |
<!-- literature:end -->

<!-- user-notes -->
## Notes
