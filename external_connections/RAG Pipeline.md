---
type: external_connection
aliases:
  - Retrieval-Augmented Generation
  - retrieval layer
  - context injection
tags:
  - external-connection
canvas-edges: []
grounding: established
sources: ["[[Zou2025-PoisonedRAG]]", "[[John2026-Veritas]]"]
---

Retrieval-Augmented Generation pipeline: a knowledge store that accepts a query, retrieves semantically similar document chunks, and injects them into the LLM's context window as grounding material.

## Agent Operations
- Embed query and perform nearest-neighbor search against a vector store
- Fetch ranked document chunks from the knowledge base
- Insert retrieved text into the system or user message before generation
- Re-rank results across multiple retrieval sources
- Hybrid search combining dense vectors and keyword indices

## Injection Surface
Any document in the knowledge store is a potential attacker-controlled surface. A poisoned chunk retrieved at query time is injected directly into the LLM context, where it can override system instructions, redirect agent behavior, or exfiltrate adjacent context content. The attack is indirect — the attacker writes to the knowledge store, not to the prompt directly.

**Inclusion rule (mechanism vs source).** `RAG Pipeline` is the *retrieval mechanism*, not the *source* of the content. Always tag the **source system** the untrusted content actually came from (e.g. [[Cloud File Storage API]], [[Email API]], [[Web Search API]], [[Git Repository]]). Add `RAG Pipeline` **only when a semantic-retrieval / vector-index layer is genuinely in the loop** — i.e. the poisoned content was pulled in by embedding similarity search, not by a direct fetch. If the agent read a file, an email, or a web page directly (no vector store), tag the source connection, **not** `RAG Pipeline`. Do not add it reflexively to every incident that involves a document.

## Products
- Pinecone
- Weaviate
- Chroma
- FAISS
- Qdrant
- Azure AI Search
- Elasticsearch with dense vectors
- pgvector (PostgreSQL extension)

## Deployed Agents
- Microsoft 365 Copilot over SharePoint knowledge bases
- Perplexity answer engine
- Enterprise document Q&A assistants
- Customer support bots grounded on product documentation
- LlamaIndex RAG pipelines
- LangChain RAG chains

<!-- literature:start -->
## Literature

**Grounding:** `established` (2 sources)

| Source | Relation | PRISMA status | Evidence (sentence from the record's abstract) |
|---|---|---|---|
| [[Zou2025-PoisonedRAG]] | demonstrates | other_methods | (abstract not ingested; relation rests on the verified title and record) |
| [[John2026-Veritas]] | measures | ai_include / human:pending | This work presents a modular dynamic evaluation environment for systematically testing and comparing defense mechanisms against prompt injection attacks in RAG architectures. |
<!-- literature:end -->
