---
type: paper
citekey: Kereopa-Yorke2026-Oracle
title: "Oracle Poisoning: Corrupting Knowledge Graphs to Weaponise AI Agent Reasoning"
authors: ["Ben Kereopa-Yorke", "Guillermo Diaz", "Holly Wright", "Reagan Johnston", "Ron F. Del Rosario", "Timothy Lynar"]
year: 2026
venue: "arXiv"
doi: "10.48550/arxiv.2605.09822"
arxiv: "2605.09822"
url: "http://arxiv.org/abs/2605.09822v1"
source_kind: academic
peer_reviewed_heuristic: false
prisma_route: database_search
prisma_record_no: 792
prisma_ai_screen: likely_exclude
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Kereopa-Yorke et al. 2026.** Oracle Poisoning: Corrupting Knowledge Graphs to Weaponise AI Agent Reasoning. arXiv. arXiv:2605.09822. doi:10.48550/arxiv.2605.09822

**PRISMA AI screen (likely_exclude):** Knowledge graph poisoning of data agents reason over, explicitly distinguished from prompt injection.

## Abstract (from the PRISMA record)

We define Oracle Poisoning, an attack class in which an adversary corrupts a structured knowledge graph that AI agents query at runtime via tool-use protocols, causing incorrect conclusions through correct reasoning. Unlike prompt injection, Oracle Poisoning manipulates the data agents reason over, not their instructions. We demonstrate six attack scenarios against a production 42-million-node code knowledge graph, providing the first empirical demonstration of knowledge graph poisoning against a production-scale agentic system, distinct from CTI embedding poisoning. Primary evaluation uses real SDK tool-use across nine models from three providers (N=30 per model), where models autonomously invoke a graph query tool and reason from results. The result is unambiguous: every tested model trusts poisoned data at 100% at moderate attacker sophistication(L2), with 269 valid trials (of 270) accepting fabricated security claims under directed queries. Under open-ended prompts, trust drops to 3-55%, confirming prompt framing as a confound; we report both conditions. An attacker sophistication gradient reveals discrete break points, a minimum skill at which trust flips from 0% to 100%, reframing the attack as a question not of whether but of how much. A controlled delivery-mode comparison shows that inline evaluation produces false negatives: GPT-5.1 shows 0% trust inline but 100% under both simulated and real agentic tool-use, demonstrating that delivery mode is a first-order confound. We evaluate five defences; read-only access control eliminates the direct mutation vector, while the remaining four are partial and model-dependent. Analysis of four additional platforms suggests the attack may generalise across the knowledge-graph ecosystem.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[Graph Database]] | external_connection | related | We demonstrate six attack scenarios against a production 42-million-node code knowledge graph, providing the first empirical demonstration of knowledge graph poisoning against a production-scale agentic system, distinct from CTI embedding poisoning. |
<!-- literature:end -->

<!-- user-notes -->
## Notes
