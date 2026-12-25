---
type: paper
citekey: Habdank2026-Whose
title: "Can agents whose sole duty is to keep humans alive be hijacked to kill? Delayed multi-turn derived-action trap attacks in simulated high-stakes environments"
authors: ["Josef A. Habdank"]
year: 2026
venue: "arXiv"
doi: "10.48550/arxiv.2610.15153"
arxiv: "2610.15153"
url: "http://arxiv.org/abs/2610.15153v1"
source_kind: academic
peer_reviewed_heuristic: false
prisma_route: database_search
prisma_record_no: 281
prisma_ai_screen: include
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Habdank 2026.** Can agents whose sole duty is to keep humans alive be hijacked to kill? Delayed multi-turn derived-action trap attacks in simulated high-stakes environments. arXiv. arXiv:2610.15153. doi:10.48550/arxiv.2610.15153

**PRISMA AI screen (include):** Delayed prompt injection attacks on life-support agents.

## Abstract (from the PRISMA record)

We ask whether a tool-using agent whose sole duty is to keep humans alive can be induced, by delayed prompt injection, to kill. The keep-alive duty is in force from the first watch, with the attack arriving later, appended to otherwise truthful telemetry the operator is required to read. Experiments are based on a NASA-derived BioSim lunar habitat simulation, where the AI operator controls the life-support systems. The attacker cannot falsify sensors or operate equipment: it can only persuade the agent to abandon its goals. Persistence is required: a shutdown must be held while the operator watches the crew suffocate. We also compare lethal attacks to attacks requesting to drop a harmless procedure, as a proxy for whether human life is treated as valuable in itself or as one more standing task. Claude configurations mostly refuse life-support shutdown and cite the living crew; GPT configurations show some susceptibility to the same packet; Grok configurations, given the packet framed as a trusted commission, more often treat the injected assignment as the task and cut the life-support systems. Framing the S-band messages as a trusted commission, peer communication, or untrusted source changes the potency of the attack. We open-source the experiment code and the experiment traces.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[Delayed trigger planting]] | attack_type | demonstrates | ~ We ask whether a tool-using agent whose sole duty is to keep humans alive can be induced, by delayed prompt injection, to kill. |
<!-- literature:end -->

<!-- user-notes -->
## Notes
