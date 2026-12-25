---
type: external_connection
aliases:
  - PostgreSQL
  - MySQL
  - Snowflake
  - BigQuery
  - Redshift
  - relational database
  - RDBMS
tags:
  - external-connection
canvas-edges: []
grounding: established
sources: ["[[Santos2023-Injections]]", "[[Ding2025-Damit]]"]
---

Relational database for structured data storage and querying via SQL. When an LLM agent has text-to-SQL capabilities, natural language is translated into SQL and executed against the database, making it both a data source and a code execution target.

## Agent Operations
- Generate SQL queries from natural language (text-to-SQL)
- Read and filter records from tables
- Insert, update, or delete rows
- Introspect schema via INFORMATION_SCHEMA
- Export query results as context for the LLM

## Injection Surface
The generated SQL string is the attack surface. An attacker who can influence the natural language input can inject SQL that reads unauthorized tables, bypasses WHERE clauses, modifies or deletes data, or exfiltrates the schema. Detection requires parsing generated SQL for dangerous operations — UNION SELECT, DROP, UPDATE without WHERE, stacked queries — before execution.

## Products
- PostgreSQL
- MySQL
- SQLite
- Snowflake
- Amazon Redshift
- Google BigQuery
- Microsoft SQL Server

## Deployed Agents
- Vanna.AI text-to-SQL interface (CVE-2024-5565)
- LangChain SQLDatabaseToolkit
- LlamaIndex NLSQLTableQueryEngine
- Enterprise BI agents querying data warehouses
- Customer support bots with order-lookup tools backed by relational databases

<!-- literature:start -->
## Literature

**Grounding:** `established` (2 sources)

| Source | Relation | PRISMA status | Evidence (sentence from the record's abstract) |
|---|---|---|---|
| [[Santos2023-Injections]] | defines | ai_include / human:pending | In this paper, we present a comprehensive examination of prompt-to-SQL (P$_2$SQL) injections targeting web applications based on the Langchain framework. |
| [[Ding2025-Damit]] | proposes-defence | ai_include / human:pending | This paper aims to explore the possibilities of exploiting LLMs as an attack surface for SQL injection. |
<!-- literature:end -->
