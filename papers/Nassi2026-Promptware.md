---
type: paper
citekey: Nassi2026-Promptware
title: "The Promptware Kill Chain: How Prompt Injections Gradually Evolved Into a Multi-Step Malware"
authors: ["Ben Nassi", "Oleg Brodt", "Bruce Schneier"]
year: 2026
venue: "CoRR"
doi: "10.48550/arxiv.2601.09625"
arxiv: "2601.09625"
url: "https://doi.org/10.48550/ARXIV.2601.09625"
source_kind: academic
peer_reviewed_heuristic: false
prisma_route: database_search
prisma_record_no: 1156
prisma_ai_screen: include
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Nassi et al. 2026.** The Promptware Kill Chain: How Prompt Injections Gradually Evolved Into a Multi-Step Malware. CoRR. arXiv:2601.09625. doi:10.48550/arxiv.2601.09625

**PRISMA AI screen (include):** Analyses evolution of prompt injection into promptware with a kill chain framework.

## Abstract (from the PRISMA record)

Prompt injection was initially framed as the large language model (LLM) analogue of SQL injection. However, over the past three years, attacks labeled as prompt injection have evolved from isolated input-manipulation exploits into multistep attack mechanisms that resemble malware. In this paper, we argue that prompt injections evolved into promptware, a new class of malware execution mechanism triggered through prompts engineered to exploit an application's LLM. We introduce a seven-stage promptware kill chain: Initial Access (prompt injection), Privilege Escalation (jailbreaking), Reconnaissance, Persistence (memory and retrieval poisoning), Command and Control, Lateral Movement, and Actions on Objective. We analyze thirty-six prominent studies and real-world incidents affecting production LLM systems and show that at least twenty-one documented attacks that traverse four or more stages of this kill chain, demonstrating that the threat model is not merely theoretical. We discuss the need for a defense-in-depth approach that addresses all stages of the promptware life cycle and review relevant countermeasures for each step. By moving the conversation from prompt injection to a promptware kill chain, our work provides analytical clarity, enables structured risk assessment, and lays a foundation for systematic security engineering of LLM-based systems.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[Multi-turn escalation]] | attack_type | related | In this paper, we argue that prompt injections evolved into promptware, a new class of malware execution mechanism triggered through prompts engineered to exploit an application's LLM. |
<!-- literature:end -->

<!-- user-notes -->
## Notes
