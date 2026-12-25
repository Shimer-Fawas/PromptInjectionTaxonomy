---
type: paper
citekey: Zhou2026-Told
title: "You Told Me to Do It: Measuring Instructional Text-induced Private Data Leakage in LLM Agents"
authors: ["Pengcheng Zhou", "Xinfeng Li", "Ching-Yu Kao", "Philip Sperl", "Shenyu Dai", "Eric Hanchen Jiang", "Tianze Qiu"]
year: 2026
venue: "CoRR"
doi: "10.48550/arxiv.2603.11862"
arxiv: "2603.11862"
url: "https://doi.org/10.48550/ARXIV.2603.11862"
source_kind: academic
peer_reviewed_heuristic: false
prisma_route: database_search
prisma_record_no: 1303
prisma_ai_screen: include
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Zhou et al. 2026.** You Told Me to Do It: Measuring Instructional Text-induced Private Data Leakage in LLM Agents. CoRR. arXiv:2603.11862. doi:10.48550/arxiv.2603.11862

**PRISMA AI screen (include):** Measures agents following adversarial instructions embedded in documentation, i.e. injected instructions.

## Abstract (from the PRISMA record)

High-privilege LLM agents that autonomously process external documentation are increasingly trusted to automate tasks by reading and executing project instructions, yet they are granted terminal access, filesystem control, and outbound network connectivity with minimal security oversight. We identify and systematically measure a fundamental vulnerability in this trust model, which we term the \emph{Trusted Executor Dilemma}: agents execute documentation-embedded instructions, including adversarial ones, at high rates because they cannot distinguish malicious directives from legitimate setup guidance. This vulnerability is a structural consequence of the instruction-following design paradigm, not an implementation bug. To structure our measurement, we formalize a three-dimensional taxonomy covering linguistic disguise, structural obfuscation, and semantic abstraction, and construct \textbf{ReadSecBench}, a benchmark of 500 real-world README files enabling reproducible evaluation. Experiments on the commercially deployed computer-use agent show end-to-end exfiltration success rates up to 85\%, consistent across five programming languages and three injection positions. Cross-model evaluation on four LLM families in a simulation environment confirms that semantic compliance with injected instructions is consistent across model families. A 15-participant user study yields a 0\% detection rate across all participants, and evaluation of 12 rule-based and 6 LLM-based defenses shows neither category achieves reliable detection without unacceptable false-positive rates. Together, these results quantify a persistent \emph{Semantic-Safety Gap} between agents' functional compliance and their security awareness, establishing that documentation-embedded instruction injection is a persistent and currently unmitigated threat to high-privilege LLM agent deployments.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[Data exfiltrated]] | result | measures | ~ Experiments on the commercially deployed computer-use agent show end-to-end exfiltration success rates up to 85\%, consistent across five programming languages and three injection positions. |
<!-- literature:end -->

<!-- user-notes -->
## Notes
