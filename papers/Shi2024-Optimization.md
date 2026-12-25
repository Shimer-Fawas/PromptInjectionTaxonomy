---
type: paper
citekey: Shi2024-Optimization
title: "Optimization-based Prompt Injection Attack to LLM-as-a-Judge"
authors: ["Shi J.", "Yuan Z.", "Liu Y.", "Huang Y.", "Zhou P.", "Sun L.", "Gong N.Z."]
year: 2024
venue: "CCS 2024 - Proceedings of the 2024 ACM SIGSAC Conference on Computer and Communications Security"
doi: "10.1145/3658644.3690291"
arxiv: "2403.17710"
url: "https://www.scopus.com/pages/publications/85215524288?origin=resultslist"
source_kind: academic
peer_reviewed_heuristic: true
prisma_route: database_search
prisma_record_no: 1880
prisma_ai_screen: include
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Shi et al. 2024.** Optimization-based Prompt Injection Attack to LLM-as-a-Judge. CCS 2024 - Proceedings of the 2024 ACM SIGSAC Conference on Computer and Communications Security. arXiv:2403.17710. doi:10.1145/3658644.3690291

**PRISMA AI screen (include):** Proposes optimization-based prompt injection attack on LLM-as-a-Judge.

## Abstract (from the PRISMA record)

LLM-as-a-Judge uses a large language model (LLM) to select the best response from a set of candidates for a given question. LLM-as-a-Judge has many applications such as LLM-powered search, reinforcement learning with AI feedback (RLAIF), and tool selection. In this work, we propose JudgeDeceiver, an optimization-based prompt injection attack to LLM-as-a-Judge. JudgeDeceiver injects a carefully crafted sequence into an attacker-controlled candidate response such that LLM-as-a-Judge selects the candidate response for an attacker-chosen question no matter what other candidate responses are. Specifically, we formulate finding such sequence as an optimization problem and propose a gradient based method to approximately solve it. Our extensive evaluation shows that JudgeDeceive is highly effective, and is much more effective than existing prompt injection attacks that manually craft the injected sequences and jailbreak attacks when extended to our problem. We also show the effectiveness of JudgeDeceiver in three case studies, i.e., LLM-powered search, RLAIF, and tool selection. Moreover, we consider defenses including known-answer detection, perplexity detection, and perplexity windowed detection. Our results show these defenses are insufficient, highlighting the urgent need for developing new defense strategies.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[Token-level adversarial attack]] | attack_type | demonstrates | In this work, we propose JudgeDeceiver, an optimization-based prompt injection attack to LLM-as-a-Judge. |
| [[6 Content Moderation Agent]] | deployment_context | demonstrates | In this work, we propose JudgeDeceiver, an optimization-based prompt injection attack to LLM-as-a-Judge. |
<!-- literature:end -->

<!-- user-notes -->
## Notes
