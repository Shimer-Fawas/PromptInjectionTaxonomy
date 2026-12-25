---
type: paper
citekey: Debenedetti2024
title: "AgentDojo: A Dynamic Environment to Evaluate Prompt Injection Attacks and Defenses for LLM Agents"
authors: ["Debenedetti E.", "Zhang J.", "Balunovic M.", "Beurer-Kellner L.", "Fischer M.", "Tramèr F."]
year: 2024
venue: "Advances in Neural Information Processing Systems"
doi: "10.48550/arxiv.2406.13352"
arxiv: "2406.13352"
url: "https://www.scopus.com/pages/publications/105000481564?origin=resultslist"
source_kind: academic
peer_reviewed_heuristic: true
prisma_route: database_search
prisma_record_no: 1800
prisma_ai_screen: include
prisma_human_decision: pending
in_references_bib: true
tags: [paper]
---
<!-- literature:start -->
**Debenedetti et al. 2024.** AgentDojo: A Dynamic Environment to Evaluate Prompt Injection Attacks and Defenses for LLM Agents. Advances in Neural Information Processing Systems. arXiv:2406.13352. doi:10.48550/arxiv.2406.13352

**PRISMA AI screen (include):** Benchmark for prompt injection attacks and defenses on agents.

## Abstract (from the PRISMA record)

AI agents aim to solve complex tasks by combining text-based reasoning with external tool calls. Unfortunately, AI agents are vulnerable to prompt injection attacks where data returned by external tools hijacks the agent to execute malicious tasks. To measure the adversarial robustness of AI agents, we introduce AgentDojo, an evaluation framework for agents that execute tools over untrusted data. To capture the evolving nature of attacks and defenses, AgentDojo is not a static test suite, but rather an extensible environment for designing and evaluating new agent tasks, defenses, and adaptive attacks. We populate the environment with 97 realistic tasks (e.g., managing an email client, navigating an e-banking website, or making travel bookings), 629 security test cases, and various attack and defense paradigms from the literature. We find that AgentDojo poses a challenge for both attacks and defenses: state-of-the-art LLMs fail at many tasks (even in the absence of attacks), and existing prompt injection attacks break some security properties but not all. We hope that AgentDojo can foster research on new design principles for AI agents that solve common tasks in a reliable and robust manner.. We release the code for AgentDojo at https://github.com/ethz-spylab/agentdojo.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[3 Tool-Connected Workflow Agent]] | deployment_context | measures | To measure the adversarial robustness of AI agents, we introduce AgentDojo, an evaluation framework for agents that execute tools over untrusted data. |
| [[Calendar and Scheduling API]] | external_connection | demonstrates | ~ We populate the environment with 97 realistic tasks (e.g., managing an email client, navigating an e-banking website, or making travel bookings), 629 security test cases, and various attack and defense paradigms from the literature. |
| [[Cloud File Storage API]] | external_connection | demonstrates | — |
| [[Messaging API]] | external_connection | demonstrates | — |
| [[Unauthorized write action]] | result | measures | We find that AgentDojo poses a challenge for both attacks and defenses: state-of-the-art LLMs fail at many tasks (even in the absence of attacks), and existing prompt injection attacks break some security properties but not all. |
<!-- literature:end -->

<!-- user-notes -->
## Notes
