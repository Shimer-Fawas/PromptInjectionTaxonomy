---
type: paper
citekey: Dou2026-Persistent
title: "From Prompt Injection to Persistent Control: Defending Agentic Harness Against Trojan Backdoors"
authors: ["Zhicheng Dou", "Xiaoxi Li", "Yuyang Hu", "Jiejun Tan", "Yiruo Cheng", "Ji-Rong Wen", "Xinyu Yang"]
year: 2026
venue: "CoRR"
doi: "10.48550/arxiv.2605.31042"
arxiv: "2605.31042"
url: "https://doi.org/10.48550/ARXIV.2605.31042"
source_kind: academic
peer_reviewed_heuristic: false
prisma_route: database_search
prisma_record_no: 526
prisma_ai_screen: include
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Dou et al. 2026.** From Prompt Injection to Persistent Control: Defending Agentic Harness Against Trojan Backdoors. CoRR. arXiv:2605.31042. doi:10.48550/arxiv.2605.31042

**PRISMA AI screen (include):** Benchmark and defense for multi-step trojan attacks seeded by prompt injection in agent files.

## Abstract (from the PRISMA record)

LLM agents are evolving from conversational chatbots to operational tools in real-world workspaces. In local agentic harnesses, an LLM can read and write files, call tools, and reuse workspace state across sessions. While such capabilities enhance utility, they also expose a new attack surface for attackers. Attackers can embed a prompt injection within a file or tool output. Agents may read this hidden instruction, store it, and execute it later. In this multi-step trojan attack paradigm, no individual step appears malicious on its own, but these steps can collectively turn untrusted text into persistent control content. However, existing defenses often inspect each step in isolation. As a result, they can block a clear harmful action, but fail to detect the earlier write operation that plants the backdoor. To reveal this threat, we introduce ClawTrojan, a benchmark designed to identify multi-step trojan attacks in local agentic harnesses. In an OpenClaw-style simulated workspace with GPT-5.4, ClawTrojan reaches a 95.5% attack success rate (ASR), while existing single-turn prompt-injection attacks produce near-zero ASR on the same model. To address this threat, we propose DASGuard, which scans control-like text in sensitive local files, traces its origin, and removes control content that does not originate from a trusted source. Our results show that DASGuard achieves strong dynamic defense by combining runtime attack blocking with sanitized commits to the workspace.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[Memory and Persistence Write Validation]] | prevention_methodology | proposes-defence | ~ In this multi-step trojan attack paradigm, no individual step appears malicious on its own, but these steps can collectively turn untrusted text into persistent control content. |
<!-- literature:end -->

<!-- user-notes -->
## Notes
