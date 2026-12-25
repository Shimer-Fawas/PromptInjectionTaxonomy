---
type: paper
citekey: Cohen2025-Here
title: "Here Comes the AI Worm: Preventing the Propagation of Adversarial Self-Replicating Prompts Within GenAI Ecosystems"
authors: ["Cohen S.", "Bitton R.", "Nassi B."]
year: 2025
venue: "CCS 2025 - Proceedings of the 2025 ACM SIGSAC Conference on Computer and Communications Security"
doi: "10.1145/3719027.3765196"
arxiv: ""
url: "https://www.scopus.com/pages/publications/105023899138?origin=resultslist"
source_kind: academic
peer_reviewed_heuristic: true
prisma_route: database_search
prisma_record_no: 1506
prisma_ai_screen: include
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Cohen et al. 2025.** Here Comes the AI Worm: Preventing the Propagation of Adversarial Self-Replicating Prompts Within GenAI Ecosystems. CCS 2025 - Proceedings of the 2025 ACM SIGSAC Conference on Computer and Communications Security. doi:10.1145/3719027.3765196

**PRISMA AI screen (include):** Self-replicating prompts causing cascading indirect prompt injections, with a guardrail.

## Abstract (from the PRISMA record)

In this paper, we show that when the communication between GenAI-powered applications relies on RAG-based inference, an attacker can initiate a computer worm-like chain reaction that we call RAGworm. This is done by crafting an adversarial self-replicating prompt that triggers a cascade of indirect prompt injections within the ecosystem and forces each affected application to perform malicious actions and compromise the RAG of additional applications. We evaluate the performance of the worm in creating a chain of malicious activities intended to promote content, distribute propaganda, and extract confidential user data within a GenAI ecosystem of GenAI-powered email assistants. We demonstrate that RAGworm can trigger the aforementioned malicious activities with a super-linear propagation rate, where each client compromises 20 new clients within the first 1-3 days (depending on the number of emails sent per day). In addition, we analyze how the performance of RAGworm is affected by various factors. Finally, we introduce the DonkeyRail, a guardrail intended to detect and prevent the propagation of RAGworm with minimal latency, high accuracy, and a low false-positive rate. We evaluate the guardrail's performance and show that it yields a true-positive rate of 1.0 with a false-positive rate of 0.017 while adding a negligible latency of 7.6-38.3 ms (depending on the number of documents retrieved). We also show that the guardrail is robust against out-of-distribution worms, consisting of unseen jailbreaking prompts and various worm use cases.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[Self-replication]] | attack_type | defines | In this paper, we show that when the communication between GenAI-powered applications relies on RAG-based inference, an attacker can initiate a computer worm-like chain reaction that we call RAGworm. |
| [[Morris II Self-Replicating AI Worm]] | incident | related | In this paper, we show that when the communication between GenAI-powered applications relies on RAG-based inference, an attacker can initiate a computer worm-like chain reaction that we call RAGworm. |
| [[Payload propagated to other systems]] | result | defines | We demonstrate that RAGworm can trigger the aforementioned malicious activities with a super-linear propagation rate, where each client compromises 20 new clients within the first 1-3 days (depending on the number of emails sent per day). |
<!-- literature:end -->

<!-- user-notes -->
## Notes
