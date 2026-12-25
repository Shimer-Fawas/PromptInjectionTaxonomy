---
type: paper
citekey: Szlobodnyik2026-Feedback
title: "Feedback-Guided Prompt Injection Defense in Retrieval-Augmented Text-to-Cypher Generation"
authors: ["Szlobodnyik G."]
year: 2026
venue: "Analytics"
doi: "10.3390/analytics5030025"
arxiv: ""
url: "https://www.scopus.com/pages/publications/105051528034?origin=resultslist"
source_kind: academic
peer_reviewed_heuristic: true
prisma_route: database_search
prisma_record_no: 502
prisma_ai_screen: include
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Szlobodnyik 2026.** Feedback-Guided Prompt Injection Defense in Retrieval-Augmented Text-to-Cypher Generation. Analytics. doi:10.3390/analytics5030025

**PRISMA AI screen (include):** Defense against prompt injection in text-to-Cypher RAG systems.

## Abstract (from the PRISMA record)

Text-to-Cypher generator systems translate natural language questions into Cypher queries, enabling intuitive interactions with graph databases such as Neo4j and Amazon Neptune. Despite recent advancements in LLM-based Cypher query generation, the vulnerabilities of the known methods—such as prompt injection attacks—are not discussed in detail. In this paper, we employ a robust Retrieval-Augmented Generation (RAG) architecture tailored specifically for text-to-Cypher tasks, leveraging dense vector retrieval to enhance query generation accuracy. We propose a dynamic and self-corrective procedure with feedback-loop-based AI architecture with Large Language Models (LLMs) for near real-time validation and correction of generated queries. We create a systematic procedure for generating datasets specifically designed to assess prompt injection robustness. Comprehensive evaluations are conducted using a diverse set of LLMs, including GPT-4o, DeepSeek R1, Claude 3.5 Sonnet and Qwen 2.5 Coder 32B Instruct. Our evaluation results indicate substantial improvements in resiliency against prompt injection attacks compared to various benchmarks. It is demonstrated that the proposed solution outperforms various training-free prompt injection defense methods.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[Graph Database]] | external_connection | proposes-defence | In this paper, we employ a robust Retrieval-Augmented Generation (RAG) architecture tailored specifically for text-to-Cypher tasks, leveraging dense vector retrieval to enhance query generation accuracy. |
| [[CVE-2024-8309 — LangChain GraphCypherQAChain Cypher Injection]] | incident | related | In this paper, we employ a robust Retrieval-Augmented Generation (RAG) architecture tailored specifically for text-to-Cypher tasks, leveraging dense vector retrieval to enhance query generation accuracy. |
<!-- literature:end -->

<!-- user-notes -->
## Notes
