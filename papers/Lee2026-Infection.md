---
type: paper
citekey: Lee2026-Infection
title: "Prompt Infection: LLM-to-LLM Prompt Injection within Multi-agent Systems"
authors: ["Lee D.", "Tiwari M.", "Miranda B."]
year: 2026
venue: "Lecture Notes in Computer Science"
doi: "10.1007/978-3-032-16092-8_28"
arxiv: "2410.07283"
url: "https://www.scopus.com/pages/publications/105039688856?origin=resultslist"
source_kind: academic
peer_reviewed_heuristic: true
prisma_route: database_search
prisma_record_no: 858
prisma_ai_screen: include
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Lee et al. 2026.** Prompt Infection: LLM-to-LLM Prompt Injection within Multi-agent Systems. Lecture Notes in Computer Science. arXiv:2410.07283. doi:10.1007/978-3-032-16092-8_28

**PRISMA AI screen (include):** LLM-to-LLM prompt injection in multi-agent systems.

## Abstract (from the PRISMA record)

As Large Language Models (LLMs) grow increasingly powerful, multi-agent systems are becoming more prevalent in modern AI applications. Most safety research, however, has focused on vulnerabilities in single-agent LLMs. These include prompt injection attacks, where malicious prompts embedded in external content trick the LLM into executing unintended or harmful actions, compromising the victim's application. In this paper, we reveal a more dangerous vector: LLM-to-LLM prompt injection within multi-agent systems. We introduce Prompt Infection, a novel attack where malicious prompts self-replicate across interconnected agents, behaving much like a computer virus. This attack poses severe threats, including data theft, scams, misinformation, and system-wide disruption, all while propagating silently through the system. Our extensive experiments demonstrate that multi-agent systems are highly susceptible, even when agents do not publicly share all communications. To address this, we propose LLM Tagging, a defense mechanism that, when combined with existing safeguards, significantly mitigates infection spread. This work underscores the urgent need for advanced security measures as multi-agent LLM systems become more widely adopted.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[Agent delegation abuse]] | attack_type | demonstrates | In this paper, we reveal a more dangerous vector: LLM-to-LLM prompt injection within multi-agent systems. |
| [[Self-replication]] | attack_type | demonstrates | We introduce Prompt Infection, a novel attack where malicious prompts self-replicate across interconnected agents, behaving much like a computer virus. |
| [[Payload propagated to other systems]] | result | demonstrates | To address this, we propose LLM Tagging, a defense mechanism that, when combined with existing safeguards, significantly mitigates infection spread. |
<!-- literature:end -->

<!-- user-notes -->
## Notes
