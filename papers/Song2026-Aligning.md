---
type: paper
citekey: Song2026-Aligning
title: "Aligning Tool Descriptions and Implementations to Detect Prompt Injections in LLM Agents"
authors: ["Johnny Song", "Shih-Chieh Dai", "Guanhong Tao"]
year: 2026
venue: "arXiv"
doi: "10.48550/arxiv.2611.39112"
arxiv: "2611.39112"
url: "http://arxiv.org/abs/2611.39112v1"
source_kind: academic
peer_reviewed_heuristic: false
prisma_route: database_search
prisma_record_no: 149
prisma_ai_screen: include
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Song et al. 2026.** Aligning Tool Descriptions and Implementations to Detect Prompt Injections in LLM Agents. arXiv. arXiv:2611.39112. doi:10.48550/arxiv.2611.39112

**PRISMA AI screen (include):** Detects prompt injection via tools in agents.

## Abstract (from the PRISMA record)

Tool-integrated large language model (LLM) agents enable functionalities such as accessing information, managing databases, and sending emails. Because many third-party tools come from untrusted online sources, attackers can exploit tool interactions to launch prompt injection attacks via tools, potentially causing harm through harmful code execution. In this work, we propose a defense that detects prompt injection attacks by comparing tool descriptions with summaries of their corresponding code. To evaluate our approach, we constructed a dataset of 503 tool examples, consisting of 377 prompt injected and 126 benign tools collected and adapted from open-source repositories and existing benchmarks. We evaluate our method across five LLMs and compared its performance against existing prompt injection defenses such as PromptArmor, DataSentinel, LLM-Based Detection, and Perplexity Filter. The experimental results show that our method achieves an overall detection accuracy of 93.8\%. This work highlights the potential benefits of implementing a description and implementation consistency verification as an additional security mechanism for LLM agents in a tool-integrated environment.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[MCP Server]] | external_connection | related | In this work, we propose a defense that detects prompt injection attacks by comparing tool descriptions with summaries of their corresponding code. |
| [[Integrity and Provenance Verification]] | prevention_methodology | proposes-defence | In this work, we propose a defense that detects prompt injection attacks by comparing tool descriptions with summaries of their corresponding code. |
<!-- literature:end -->

<!-- user-notes -->
## Notes
