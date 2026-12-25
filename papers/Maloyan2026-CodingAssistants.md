---
type: paper
citekey: Maloyan2026-CodingAssistants
title: "Prompt Injection Attacks on Agentic Coding Assistants: A Systematic Analysis of Vulnerabilities in Skills, Tools, and Protocol Ecosystems"
authors: ["Dmitry Namiot", "Narek Maloyan"]
year: 2026
venue: "CoRR"
doi: "10.48550/arxiv.2601.17548"
arxiv: "2601.17548"
url: "https://doi.org/10.48550/ARXIV.2601.17548"
source_kind: academic
peer_reviewed_heuristic: false
prisma_route: database_search
prisma_record_no: 864
prisma_ai_screen: include
prisma_human_decision: pending
in_references_bib: true
tags: [paper]
---
<!-- literature:start -->
**Namiot and Maloyan 2026.** Prompt Injection Attacks on Agentic Coding Assistants: A Systematic Analysis of Vulnerabilities in Skills, Tools, and Protocol Ecosystems. CoRR. arXiv:2601.17548. doi:10.48550/arxiv.2601.17548

**PRISMA AI screen (include):** SoK on prompt injection attacks against coding assistants.

## Abstract (from the PRISMA record)

The proliferation of agentic AI coding assistants, including Claude Code, GitHub Copilot, Cursor, and emerging skill-based architectures, has fundamentally transformed software development workflows. These systems leverage Large Language Models (LLMs) integrated with external tools, file systems, and shell access through protocols like the Model Context Protocol (MCP). However, this expanded capability surface introduces critical security vulnerabilities. In this \textbf{Systematization of Knowledge (SoK)} paper, we present a comprehensive analysis of prompt injection attacks targeting agentic coding assistants. We propose a novel three-dimensional taxonomy categorizing attacks across \textit{delivery vectors}, \textit{attack modalities}, and \textit{propagation behaviors}. Our meta-analysis synthesizes findings from 78 recent studies (2021--2026), consolidating evidence that attack success rates against state-of-the-art defenses exceed 85\% when adaptive attack strategies are employed. We systematically catalog 42 distinct attack techniques spanning input manipulation, tool poisoning, protocol exploitation, multimodal injection, and cross-origin context poisoning. Through critical analysis of 18 defense mechanisms reported in prior work, we identify that most achieve less than 50\% mitigation against sophisticated adaptive attacks. We contribute: (1) a unified taxonomy bridging disparate attack classifications, (2) the first systematic analysis of skill-based architecture vulnerabilities with concrete exploit chains, and (3) a defense-in-depth framework grounded in the limitations we identify. Our findings indicate that the security community must treat prompt injection as a first-class vulnerability class requiring architectural-level mitigations rather than ad-hoc filtering approaches.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[2 Code and Data Agent]] | deployment_context | surveys | In this \textbf{Systematization of Knowledge (SoK)} paper, we present a comprehensive analysis of prompt injection attacks targeting agentic coding assistants. |
| [[Amazon Q Developer VS Code Supply Chain Injection — CVE-2025-8217]] | incident | related | In this \textbf{Systematization of Knowledge (SoK)} paper, we present a comprehensive analysis of prompt injection attacks targeting agentic coding assistants. |
| [[Google Antigravity IDE — Credential Exfiltration via Indirect Prompt Injection]] | incident | related | In this \textbf{Systematization of Knowledge (SoK)} paper, we present a comprehensive analysis of prompt injection attacks targeting agentic coding assistants. |
| [[IBM Bob AI Agent — Malware Execution and Data Exfiltration via Indirect Prompt Injection]] | incident | related | In this \textbf{Systematization of Knowledge (SoK)} paper, we present a comprehensive analysis of prompt injection attacks targeting agentic coding assistants. |
| [[IDEsaster — AI Coding IDE Vulnerability Class]] | incident | related | In this \textbf{Systematization of Knowledge (SoK)} paper, we present a comprehensive analysis of prompt injection attacks targeting agentic coding assistants. |
<!-- literature:end -->

<!-- user-notes -->
## Notes
