---
type: paper
citekey: Wang2026-Aligning
title: "Aligning Provenance with Authorization: A Dual-Graph Defense for LLM Agents"
authors: ["Peiran Wang", "Ying Li", "Yuan Tian"]
year: 2026
venue: "arXiv"
doi: "10.48550/arxiv.2605.26497"
arxiv: "2605.26497"
url: "http://arxiv.org/abs/2605.26497v1"
source_kind: academic
peer_reviewed_heuristic: false
prisma_route: database_search
prisma_record_no: 148
prisma_ai_screen: include
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Wang et al. 2026.** Aligning Provenance with Authorization: A Dual-Graph Defense for LLM Agents. arXiv. arXiv:2605.26497. doi:10.48550/arxiv.2605.26497

**PRISMA AI screen (include):** Dual-graph defense against indirect prompt injection in agents.

## Abstract (from the PRISMA record)

LLM-based agents are increasingly deployed in high-stakes scenarios such as email management, financial transactions, and code execution, where they interact with the external world through tool calling. During execution, these agents must read external data sources (emails, webpages, files) that attackers can control; through indirect prompt injection, attackers embed malicious instructions in this data to manipulate agents into performing unauthorized operations such as transferring funds to attacker-controlled accounts. Existing defenses either perform tool-call-level value checking without tracking where parameter values originate, or analyze execution traces from a single perspective without a clean authorization baseline for comparison. We propose AuthGraph, a dual-graph alignment defense framework that constructs two complementary graphs: an injected reasoning graph that models information provenance from the actual execution trajectory (including potentially manipulated attributions), and an authorization graph derived from the user's intent in an isolated clean context that is information-theoretically impossible to be influenced by injection; a graph alignment checker then structurally compares the two graphs to detect both tool-level and parameter-source-level deviations. On AgentDojo, AuthGraph reduces the attack success rate from 40% to 1% while maintaining 76% task completion rate on GPT-4o; on AgentDyn, it reduces the attack success rate from 39% to 2% while preserving 51% utility, outperforming state-of-the-art defenses including CaMeL, DRIFT, and Progent. To our knowledge, AuthGraph is the first agent security defense to structurally compare authorization specifications against execution provenance at the parameter-source level, achieving fine-grained injection detection without sacrificing agent flexibility.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[Integrity and Provenance Verification]] | prevention_methodology | proposes-defence | We propose AuthGraph, a dual-graph alignment defense framework that constructs two complementary graphs: an injected reasoning graph that models information provenance from the actual execution trajectory (including potentially manipulated attributions), and ... |
<!-- literature:end -->

<!-- user-notes -->
## Notes
