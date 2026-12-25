---
type: paper
citekey: Pulipaka2026-Memory
title: "Hidden in Memory: Sleeper Memory Poisoning in LLM Agents"
authors: ["Sidharth Pulipaka", "Stanislau Hlebik", "Leonidas Raghav", "Sahar Abdelnabi", "Vyas Raina", "Ivaxi Sheth", "Mario Fritz"]
year: 2026
venue: "arXiv"
doi: "10.48550/arxiv.2605.15338"
arxiv: "2605.15338"
url: "http://arxiv.org/abs/2605.15338v2"
source_kind: academic
peer_reviewed_heuristic: false
prisma_route: database_search
prisma_record_no: 569
prisma_ai_screen: needs_human
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Pulipaka et al. 2026.** Hidden in Memory: Sleeper Memory Poisoning in LLM Agents. arXiv. arXiv:2605.15338. doi:10.48550/arxiv.2605.15338

**PRISMA AI screen (needs_human):** Injected external content poisons agent memory, delivering instructions at inference time; contrasted with prompt injection.

## Abstract (from the PRISMA record)

Large language models are increasingly augmented with persistent memory, allowing assistants to store user-specific information across sessions for personalization and continuity. This statefulness introduces a new security risk: adversarial content can corrupt what an assistant remembers and thereby influence future interactions. We propose and study sleeper memory poisoning, a delayed attack in which an adversary manipulates external context, such as a document, webpage, or repository, to cause the assistant to store a fabricated memory about the user. Unlike conventional prompt injection, the attack can remain dormant and re-emerge across multiple later conversations. We evaluate the full attack pipeline: whether poisoned memories are written, later retrieved, and ultimately used to steer the following conversations. Across stateful LLM assistants, poisoned memories were added up to 99.8% on GPT-5.5 and 95% on Kimi-K2.6. Crucially, among successful retrievals, poisoned memories cause attacker-intended agentic actions in 60-89% of evaluations across models. These results show that persistent memory can act as a long-term attack surface across multiple future conversations.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[Delayed trigger planting]] | attack_type | demonstrates | We propose and study sleeper memory poisoning, a delayed attack in which an adversary manipulates external context, such as a document, webpage, or repository, to cause the assistant to store a fabricated memory about the user. |
| [[Memory poisoning]] | attack_type | demonstrates | We propose and study sleeper memory poisoning, a delayed attack in which an adversary manipulates external context, such as a document, webpage, or repository, to cause the assistant to store a fabricated memory about the user. |
| [[Microsoft AI Recommendation Poisoning — Hidden URL Instructions Manipulate Persistent AI Memory for Commercial Gain]] | incident | related | We propose and study sleeper memory poisoning, a delayed attack in which an adversary manipulates external context, such as a document, webpage, or repository, to cause the assistant to store a fabricated memory about the user. |
<!-- literature:end -->

<!-- user-notes -->
## Notes
