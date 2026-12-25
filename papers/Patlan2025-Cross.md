---
type: paper
citekey: Patlan2025-Cross
title: "Cross-User Poisoning: User-Task Boundary Failures in Multi-User Collaborative Language Agents"
authors: ["Atharv Singh Patlan", "Peiyao Sheng", "S. Ashwin Hebbar", "Prateek Mittal", "Pramod Viswanath"]
year: 2025
venue: "arXiv"
doi: "10.48550/arxiv.2511.17671"
arxiv: "2511.17671"
url: "http://arxiv.org/abs/2511.17671v2"
source_kind: academic
peer_reviewed_heuristic: false
prisma_route: database_search
prisma_record_no: 1421
prisma_ai_screen: needs_human
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Patlan et al. 2025.** Cross-User Poisoning: User-Task Boundary Failures in Multi-User Collaborative Language Agents. arXiv. arXiv:2511.17671. doi:10.48550/arxiv.2511.17671

**PRISMA AI screen (needs_human):** Studies injected messages in shared context of multi-user agents, compared to prompt injection.

## Abstract (from the PRISMA record)

Language agents are moving from single-user assistants to shared collaborators in workspaces, forums, and group chats. A shared agent observes interleaved messages from multiple users, maintains persistent context, and executes tool actions, creating a boundary problem absent from standard single-user agents: the agent must decide not only whether an instruction is safe, but which user or task it is allowed to govern. We identify cross-user poisoning (CUP), where an adversary injects a message into shared context that is later applied while the agent serves a benign user, causing unauthorized actions or responses outside the instruction's intended scope. We validate CUP on two deployed multi-user agents, Continua and ElizaOS, and introduce MURMUR, a framework for evaluating shared-context agents under concurrent multi-user interactions. Across Slack, Workspace, and Airline domains, CUP achieves high attack success, persists across later interactions, and remains substantially more effective than matched prompt-injection attacks. We evaluate boundary-scoping defenses and find that context summarization alone is insufficient, while task clustering and provenance prompting substantially reduce non-adaptive propagation. These results show that robust multi-user agents require explicit user/task scoping rather than generic input filtering or context compression.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[Messaging API]] | external_connection | related | We identify cross-user poisoning (CUP), where an adversary injects a message into shared context that is later applied while the agent serves a benign user, causing unauthorized actions or responses outside the instruction's intended scope. |
| [[Cross-boundary access achieved]] | result | demonstrates | We identify cross-user poisoning (CUP), where an adversary injects a message into shared context that is later applied while the agent serves a benign user, causing unauthorized actions or responses outside the instruction's intended scope. |
<!-- literature:end -->

<!-- user-notes -->
## Notes
