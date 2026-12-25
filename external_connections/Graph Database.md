---
type: external_connection
aliases:
  - Neo4j
  - Graph Store
  - Property Graph Database
tags:
  - external-connection
grounding: partial
sources: ["[[Szlobodnyik2026-Feedback]]", "[[Kereopa-Yorke2026-Oracle]]"]
---

A database that stores data as nodes and relationships rather than tables and rows, queried via a graph query language such as Cypher (Neo4j), Gremlin, or SPARQL. Requires separate detection logic from SQL injection defenses due to distinct syntax, traversal semantics, and destructive operations.

## Agent Operations
- Translate natural language into Cypher, Gremlin, or SPARQL queries
- Traverse relationship graphs to retrieve connected entities
- Read node properties and relationship attributes
- Mutate graph data (create/update nodes and relationships)
- Perform multi-hop path queries for knowledge graph reasoning
- Use as a RAG source for graph-structured knowledge bases (GraphRAG)

## Injection Surface
The generated graph query string is the attack surface. Injected Cypher can invoke destructive operations — DETACH DELETE, REMOVE — or traverse to nodes outside the intended scope. Graph databases used as RAG sources introduce a secondary indirect injection vector: retrieved graph content injected into LLM context can carry malicious instructions. Detection requires query-language-specific logic separate from SQL injection defenses.

## Products
- Neo4j
- Amazon Neptune
- ArangoDB
- TigerGraph
- Memgraph
- Weaviate (as a graph + vector store)

## Deployed Agents
- SAP Knowledge Graph linking customers, invoices, and supply chain for Joule agents
- Microsoft GraphRAG (knowledge graph built from document corpora)
- LangChain Neo4j integration
- LlamaIndex knowledge graph query engines
- Enterprise knowledge management systems using graph-structured data

<!-- literature:start -->
## Literature

**Grounding:** `partial` (2 sources)

| Source | Relation | PRISMA status | Evidence (sentence from the record's abstract) |
|---|---|---|---|
| [[Szlobodnyik2026-Feedback]] | proposes-defence | ai_include / human:pending | In this paper, we employ a robust Retrieval-Augmented Generation (RAG) architecture tailored specifically for text-to-Cypher tasks, leveraging dense vector retrieval to enhance query generation accuracy. |
| [[Kereopa-Yorke2026-Oracle]] | related | ai_likely_exclude / human:pending | We demonstrate six attack scenarios against a production 42-million-node code knowledge graph, providing the first empirical demonstration of knowledge graph poisoning against a production-scale agentic system, distinct from CTI embedding poisoning. |
<!-- literature:end -->
