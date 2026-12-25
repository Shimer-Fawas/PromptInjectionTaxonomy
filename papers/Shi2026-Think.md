---
type: paper
citekey: Shi2026-Think
title: "Think Twice Before You Act: Protecting LLM Agents Against Tool Description Poisoning via Isolated Planning"
authors: ["Shi S.", "Wang X.", "Zhang C.", "Li H.", "Lou W.", "Hou T.", "Vorobeychik Y.", "Zhang C.", "Zhang N."]
year: 2026
venue: "Proceedings of Machine Learning Research"
doi: "10.48550/arxiv.2606.20922"
arxiv: "2606.20922"
url: "https://www.scopus.com/pages/publications/105057124406?origin=resultslist"
source_kind: academic
peer_reviewed_heuristic: true
prisma_route: database_search
prisma_record_no: 1165
prisma_ai_screen: needs_human
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Shi et al. 2026.** Think Twice Before You Act: Protecting LLM Agents Against Tool Description Poisoning via Isolated Planning. Proceedings of Machine Learning Research. arXiv:2606.20922. doi:10.48550/arxiv.2606.20922

**PRISMA AI screen (needs_human):** Defence against tool description poisoning, a prompt-injection-like attack, evaluating prompt injection defenses on AgentDojo.

## Abstract (from the PRISMA record)

The integration of external tools has substantially expanded the capabilities of large language model (LLM) agents, but it also introduces new attack surfaces beyond prompt injection. In particular, cross-tool description poisoning can manipulate planner-visible tool metadata to steer an agent's trajectory, even if the poisoned tool itself is never chosen. To understand the effectiveness of existing defenses against this emerging threat, we first evaluate several prompt-injection defenses and find that they transfer poorly to cross-tool description poisoning. A key observation is that poisoned descriptions persist in the planning context across steps, enabling continuous influence over subsequent tool choices. Building on this insight, we propose Tool-Guard, a novel system-level defense based on a new concept called isolated planning, in which tool invocations that are detected as misaligned or suspicious cause the corresponding tool to be placed in a quarantined list (the influenced list), breaking further influence from poisoned descriptions. With this influence isolated, the tool can continue to be used to support the task, enabling a robust defense that preserves legitimate tool utility. Experiments on the AgentDojo and ASB benchmarks show that Tool-Guard substantially reduces attack success while maintaining high task utility. Our code is available at https://github.com/shishishi123/Tool-Guard.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[MCP Server]] | external_connection | related | ~ The integration of external tools has substantially expanded the capabilities of large language model (LLM) agents, but it also introduces new attack surfaces beyond prompt injection. |
| [[MCP Tool Poisoning, Rug Pull and Shadowing — Invariant Labs]] | incident | related | Building on this insight, we propose Tool-Guard, a novel system-level defense based on a new concept called isolated planning, in which tool invocations that are detected as misaligned or suspicious cause the corresponding tool to be placed in a quarantined ... |
| [[Integrity and Provenance Verification]] | prevention_methodology | proposes-defence | ~ The integration of external tools has substantially expanded the capabilities of large language model (LLM) agents, but it also introduces new attack surfaces beyond prompt injection. |
<!-- literature:end -->

<!-- user-notes -->
## Notes
