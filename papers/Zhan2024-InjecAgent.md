---
type: paper
citekey: Zhan2024-InjecAgent
title: "INJECAGENT: Benchmarking Indirect Prompt Injections in Tool-Integrated Large Language Model Agents"
authors: ["Zhan Q.", "Liang Z.", "Ying Z.", "Kang D."]
year: 2024
venue: "Proceedings of the Annual Meeting of the Association for Computational Linguistics"
doi: "10.18653/v1/2024.findings-acl.624"
arxiv: "2403.02691"
url: "https://www.scopus.com/pages/publications/85205291586?origin=resultslist"
source_kind: academic
peer_reviewed_heuristic: true
prisma_route: database_search
prisma_record_no: 1859
prisma_ai_screen: include
prisma_human_decision: pending
in_references_bib: true
tags: [paper]
---
<!-- literature:start -->
**Zhan et al. 2024.** INJECAGENT: Benchmarking Indirect Prompt Injections in Tool-Integrated Large Language Model Agents. Proceedings of the Annual Meeting of the Association for Computational Linguistics. arXiv:2403.02691. doi:10.18653/v1/2024.findings-acl.624

**PRISMA AI screen (include):** Benchmark for indirect prompt injection against tool-integrated agents.

## Abstract (from the PRISMA record)

Recent work has embodied LLMs as agents, allowing them to access tools, perform actions, and interact with external content (e.g., emails or websites). However, external content introduces the risk of indirect prompt injection (IPI) attacks, where malicious instructions are embedded within the content processed by LLMs, aiming to manipulate these agents into executing detrimental actions against users. Given the potentially severe consequences of such attacks, establishing benchmarks to assess and mitigate these risks is imperative. In this work, we introduce InjecAgent, a benchmark designed to assess the vulnerability of tool-integrated LLM agents to IPI attacks. InjecAgent comprises 1,054 test cases covering 17 different user tools and 62 attacker tools. We categorize attack intentions into two primary types: direct harm to users and exfiltration of private data. We conduct a comprehensive evaluation of 30 different LLM agents and show that agents are vulnerable to IPI attacks, with ReAct-prompted GPT-4 vulnerable to attacks 24% of the time. Further investigation into an enhanced setting, where the attacker instructions are reinforced with a hacking prompt, shows additional increases in success rates. Our findings raise questions about the widespread deployment of LLM Agents.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[3 Tool-Connected Workflow Agent]] | deployment_context | measures | In this work, we introduce InjecAgent, a benchmark designed to assess the vulnerability of tool-integrated LLM agents to IPI attacks. |
| [[Unauthorized write action]] | result | measures | In this work, we introduce InjecAgent, a benchmark designed to assess the vulnerability of tool-integrated LLM agents to IPI attacks. |
<!-- literature:end -->

<!-- user-notes -->
## Notes
