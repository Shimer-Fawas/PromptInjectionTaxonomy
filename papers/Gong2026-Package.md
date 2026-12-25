---
type: paper
citekey: Gong2026-Package
title: "Package Hallucination Attacks on Coding Agents through Prompt Injection in Rule Files"
authors: ["Neil Zhenqiang Gong", "Zhengyuan Jiang", "Yupu Wang", "Reachal Wang"]
year: 2026
venue: "CoRR"
doi: "10.48550/arxiv.2610.09264"
arxiv: "2610.09264"
url: "https://doi.org/10.48550/ARXIV.2610.09264"
source_kind: academic
peer_reviewed_heuristic: false
prisma_route: database_search
prisma_record_no: 800
prisma_ai_screen: include
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Gong et al. 2026.** Package Hallucination Attacks on Coding Agents through Prompt Injection in Rule Files. CoRR. arXiv:2610.09264. doi:10.48550/arxiv.2610.09264

**PRISMA AI screen (include):** Attack injecting malicious prompts into agent rule files.

## Abstract (from the PRISMA record)

Modern agentic coding frameworks increasingly rely on community-shared rule files (e.g., AGENTS.md or .cursorrules) to guide autonomous code generation, yet the security risks of this pipeline remain underexplored. To bridge this gap, we introduce the package hallucination attack, where an attacker injects malicious prompts into benign rule files to induce coding agents to replace legitimate dependencies with attacker-controlled packages. To obtain effective malicious prompts injected into rule files, we propose PackHallu, an evolutionary optimization framework that iteratively rewrites these injected prompts using trajectory-level feedback and LLM-guided mutations. Evaluations across multiple benchmarks, LLMs, and agent frameworks show that PackHallu achieves high attack success rates and strong transferability across diverse models and agent combinations. Our findings demonstrate that coding agents are vulnerable to package hallucination attacks, highlighting the urgent need for stronger security safeguards in autonomous coding systems.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[Software and Developer Tooling]] | industry | demonstrates | To bridge this gap, we introduce the package hallucination attack, where an attacker injects malicious prompts into benign rule files to induce coding agents to replace legitimate dependencies with attacker-controlled packages. |
| [[Configuration altered]] | result | demonstrates | To bridge this gap, we introduce the package hallucination attack, where an attacker injects malicious prompts into benign rule files to induce coding agents to replace legitimate dependencies with attacker-controlled packages. |
| [[Malicious code committed]] | result | demonstrates | To bridge this gap, we introduce the package hallucination attack, where an attacker injects malicious prompts into benign rule files to induce coding agents to replace legitimate dependencies with attacker-controlled packages. |
<!-- literature:end -->

<!-- user-notes -->
## Notes
