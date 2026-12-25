---
type: paper
citekey: Bouras2026-Authority
title: "Authority Is Not a String: A Capability-Scoped Harness for Prompt-Injection-Resistant Coding Agents"
authors: ["Bouras D.S.", "Dai Y.", "Mechtaev S."]
year: 2026
venue: "LMPL 2026 - Proceedings of the 2nd ACM SIGPLAN International Workshop on Language Models and Programming Languages, Co-located with ISSTA/SPLASH 2026"
doi: "10.1145/3843750.3843843"
arxiv: "2609.08371"
url: "https://www.scopus.com/pages/publications/105054994157?origin=resultslist"
source_kind: academic
peer_reviewed_heuristic: true
prisma_route: database_search
prisma_record_no: 207
prisma_ai_screen: include
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Bouras et al. 2026.** Authority Is Not a String: A Capability-Scoped Harness for Prompt-Injection-Resistant Coding Agents. LMPL 2026 - Proceedings of the 2nd ACM SIGPLAN International Workshop on Language Models and Programming Languages, Co-located with ISSTA/SPLASH 2026. arXiv:2609.08371. doi:10.1145/3843750.3843843

**PRISMA AI screen (include):** Capability-scoped harness defending coding agents from indirect prompt injection.

## Abstract (from the PRISMA record)

Coding agents use system-level tools to read files, execute commands, and modify source code. Within the agent’s sandbox, these tools often carry ambient authority : naming a resource is sufficient to act on it. Indirect prompt injection exploits this authority by placing instructions in repository files or tool output that cause the agent to perform actions the user did not request. We propose CapScope, a harness-level authorization mechanism that restricts tool use without requiring the model to identify malicious text. Before repository contents or tool output are read, CapScope derives a task-wide authority ceiling from trusted input. It then assigns each agent a separate set of typed capabilities, stored outside the model’s context. Every tool call is checked against the capabilities of the agent that issued it. Permissions assigned to one sub-agent are therefore not automatically available to another. An injection may cause an agent to request an action, but the request is blocked unless that agent already has the required capability. We implement CapScope on the Pi coding agent and evaluate it in a repair workflow where an orchestrator delegates subtasks to separate sub-agents. The evaluation covers five Python tasks, five injection surfaces, four authorization conditions, and three trials per cell (300 runs). The injected effect executes in 33–47/75 runs under the ambient-authority and global-policy baselines, compared with 3/75 under CapScope. CapScope completes 68/75 repairs, while the baselines complete 68–72/75.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[Information-Flow Control and Policy Enforcement]] | prevention_methodology | proposes-defence | ~ Indirect prompt injection exploits this authority by placing instructions in repository files or tool output that cause the agent to perform actions the user did not request. |
<!-- literature:end -->

<!-- user-notes -->
## Notes
