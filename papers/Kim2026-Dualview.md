---
type: paper
citekey: Kim2026-Dualview
title: "DualView: Preventing Indirect Prompt Injection in Personal AI Agents"
authors: ["Juhee Kim", "Taehyun Kang", "Young Min Kim", "Byoungyoung Lee", "Woohyuk Choi"]
year: 2026
venue: "CoRR"
doi: "10.48550/arxiv.2607.03821"
arxiv: "2607.03821"
url: "https://doi.org/10.48550/ARXIV.2607.03821"
source_kind: academic
peer_reviewed_heuristic: false
prisma_route: database_search
prisma_record_no: 425
prisma_ai_screen: include
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Kim et al. 2026.** DualView: Preventing Indirect Prompt Injection in Personal AI Agents. CoRR. arXiv:2607.03821. doi:10.48550/arxiv.2607.03821

**PRISMA AI screen (include):** Defense against indirect prompt injection in personal agents.

## Abstract (from the PRISMA record)

Personal AI agents that run on the user's local machine automate daily tasks including web search, email, and file management. Their access to computer resources, including the network, file system, and shell, exposes them to indirect prompt injection (IPI) attacks. Prior Dual LLM defenses block IPI by replacing untrusted data with symbols that the agent can reference but not read. However, they track untrusted data only inside the agent's context, so when the agent saves and later rereads untrusted data, that data, possibly an attacker's prompt, can return as trusted data rather than as a symbol, which we call stored IPI. Operating on the user's real environment is what makes agents like OpenClaw practical, and is exactly why a defense that ignores it is incomplete. Preserving symbols in such an environment is hard, because humans and programs need original data. We present DualView, which extends untrusted data tracking from the agent's context to the user's environment, including the file system, shell, network, and other agents, by giving each channel two views. In AgentView, the agent sees untrusted data as symbols even after writing it out and reading it back, blocking stored IPI, while HumanView preserves original data for humans and tools. DualView routes each tool call to the right view and synchronizes data across the two views. DualView deploys as an OpenClaw plugin using only tool hooks, without changing the agent's tool-call logic or tool implementations. DualView deterministically prevents instructions in untrusted data from directly steering the agent's tool calls; this guarantee does not depend on recognizing the evaluated attack templates. In our evaluation on an IPI benchmark and PinchBench, DualView blocked every tested IPI attack, including stored IPI. On PinchBench, its utility drop was within 1.8 to 6.4 points.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[Local File System]] | external_connection | related | We present DualView, which extends untrusted data tracking from the agent's context to the user's environment, including the file system, shell, network, and other agents, by giving each channel two views. |
<!-- literature:end -->

<!-- user-notes -->
## Notes
