---
type: paper
citekey: Lee2026-Chatinject
title: "ChatInject: Abusing Chat Templates for Prompt Injection in LLM Agents"
authors: ["Hwanhee Lee", "Hwan Chang", "Yonghyun Jun"]
year: 2026
venue: "ICLR"
doi: "10.48550/arxiv.2509.22830"
arxiv: "2509.22830"
url: "https://proceedings.iclr.cc/paper_files/paper/2026/hash/2a48e053db5f0cd57015a33bbc3f794b-Abstract-Conference.html"
source_kind: academic
peer_reviewed_heuristic: true
prisma_route: database_search
prisma_record_no: 305
prisma_ai_screen: include
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Lee et al. 2026.** ChatInject: Abusing Chat Templates for Prompt Injection in LLM Agents. ICLR. arXiv:2509.22830. doi:10.48550/arxiv.2509.22830

**PRISMA AI screen (include):** Attack using chat templates for indirect prompt injection.

## Abstract (from the PRISMA record)

The growing deployment of large language model (LLM) based agents that interact with external environments has created new attack surfaces for adversarial manipulation. One major threat is indirect prompt injection, where attackers embed malicious instructions in external environment output, causing agents to interpret and execute them as if they were legitimate prompts. While previous research has focused primarily on plain-text injection attacks, we find a significant yet underexplored vulnerability: LLMs'dependence on structured chat templates and their susceptibility to contextual manipulation through persuasive multi-turn dialogues. To this end, we introduce ChatInject, an attack that formats malicious payloads to mimic native chat templates, thereby exploiting the model's inherent instruction-following tendencies. Building on this foundation, we develop a persuasion-driven Multi-turn variant that primes the agent across conversational turns to accept and execute otherwise suspicious actions. Through comprehensive experiments across frontier LLMs, we demonstrate three critical findings: (1) ChatInject achieves significantly higher average attack success rates than traditional prompt injection methods, improving from 5.18% to 32.05% on AgentDojo and from 15.13% to 45.90% on InjecAgent, with multi-turn dialogues showing particularly strong performance at average 52.33% success rate on InjecAgent, (2) chat-template-based payloads demonstrate strong transferability across models and remain effective even against closed-source LLMs, despite their unknown template structures, and (3) existing prompt-based defenses are largely ineffective against this attack approach, especially against Multi-turn variants. These findings highlight vulnerabilities in current agent systems.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[Markup and structure exploitation]] | attack_type | demonstrates | While previous research has focused primarily on plain-text injection attacks, we find a significant yet underexplored vulnerability: LLMs'dependence on structured chat templates and their susceptibility to contextual manipulation through persuasive ... |
<!-- literature:end -->

<!-- user-notes -->
## Notes
