---
type: paper
citekey: Day2026-Workspace
title: "Workspace Topology as an Attack Vector in Agentic Coding Assistants"
authors: ["Alexandre G. R. Day", "Pradeep Yadlapalli", "Sriram Venkatapathy", "Thomas Paniagua", "Nick Raines", "Sahil Wadhwa", "Himanshu Kumar", "Andy Luo", "Sudeep Panyam", "Rikhiya Ghosh", "Pranab Mohanty", "Giri Iyengar"]
year: 2026
venue: "arXiv"
doi: "10.48550/arxiv.2608.14876"
arxiv: "2608.14876"
url: "http://arxiv.org/abs/2608.14876v1"
source_kind: academic
peer_reviewed_heuristic: false
prisma_route: database_search
prisma_record_no: 1302
prisma_ai_screen: include
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Day et al. 2026.** Workspace Topology as an Attack Vector in Agentic Coding Assistants. arXiv. arXiv:2608.14876. doi:10.48550/arxiv.2608.14876

**PRISMA AI screen (include):** Empirical study of indirect prompt injection in coding assistants.

## Abstract (from the PRISMA record)

Agentic coding assistants are finding widespread use, not just in new code development but in quickly ingesting and leveraging third-party code. This opens up a risk of malicious code being ingested as these coding tools operate with broad filesystem access inside developer workspaces. In this paper, we extensively study the impact of different dimensions of a novel attack surface we term workspace topology -- defined via directory depth, codebase modularity, in-file injection position and context framing -- on the attack success rate of adversarial prompt injection attempts. We perform an empirical study of indirect prompt injection (IPI) across a diverse set of open-source repositories spanning 10 languages and 6 engineering domains, evaluating three IPI entry points against open-weight models operating open source code harnesses. We find that workspace topology measurably affects IPI success. Specifically, changes in codebase modularity can significantly alter the Attack Success Rate (ASR), with highly modular environments demonstrating significantly lower attack success rates. Furthermore, context framing and introduction of security-cues in the workspace can also alter the ASR. Our findings offer practical value for the evaluation and security testing of coding agents across diverse settings, while underscoring the importance of an uncontaminated testing environment to obtain reliable results and conclusions.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[Local File System]] | external_connection | demonstrates | In this paper, we extensively study the impact of different dimensions of a novel attack surface we term workspace topology -- defined via directory depth, codebase modularity, in-file injection position and context framing -- on the attack success rate of ... |
<!-- literature:end -->

<!-- user-notes -->
## Notes
