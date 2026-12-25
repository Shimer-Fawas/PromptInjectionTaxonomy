---
type: deployment_context
false_positive_sensitivity: medium
aliases:
  - 2.1 Autonomous Coding Agent
  - 2.3 Code Review Agent
  - 2.4 Text-to-SQL and NL Data Querying
  - 2.5 CI CD and DevOps Agent
  - 2.6 NL-to-Graph Query Assistant
tags: [deployment-context]
grounding: established
sources: ["[[Maloyan2026-CodingAssistants]]", "[[Santos2023-Injections]]", "[[Zhang2025-Shell]]", "[[Nakibly2026-Injecting]]", "[[Zhu2026-CIPR]]"]
---
An agent whose job is to **produce or execute code, queries, or pipeline actions**: writing and running programs, reviewing diffs, translating natural language to SQL or graph queries, and operating inside CI/CD and deploy infrastructure. The unifying property is the **highest blast radius in the taxonomy** — a successful injection reaches a shell, a repository, a build pipeline, or a database, so the output is *executed*, not merely read.

## Boundary rule — read before assigning

Assign `2` whenever the product's deliverable is code, a query, or a pipeline action — regardless of which technical sub-surface it targets (filesystem, shell, Git, CI/CD, SQL, graph DB). The old `2.x` split (coding vs review vs SQL vs graph vs CI/CD) drew boundaries a detector does not need: they share the same "generated text becomes an executed instruction" threat.

**Skill / supply-chain attacks belong here.** A coding agent that loads capabilities from a skill / plugin / MCP-server registry (ClawHub, MCP catalogs, IDE plugin stores) is `2`. When the attack arrives through a **poisoned skill, plugin, or MCP server** consumed by such an agent, classify it `2` — do not let "installs from a marketplace" pull it to [[3 Tool-Connected Workflow Agent]]. The tell: the compromised component is a *developer capability the agent executes* (reads files, runs shell, commits code), not a cross-SaaS OAuth chain. The `[[Agent Skill Registry]]` connection is a strong `2` signal unless the consumer is plainly non-developer.

**Not `2`:** a general assistant that writes a snippet in passing is [[1 Conversational Assistant]] — code is one of the thousand things it does. `2` is for products *built* to code / query.

## History

Consolidation of 2026-07-19: merged `2.1` Autonomous Coding Agent, `2.3` Code Review Agent, `2.4` Text-to-SQL, `2.5` CI/CD and DevOps, and `2.6` NL-to-Graph. All shared the "generated text is executed" threat and near-identical incident-response needs.

## External Connections
- [[Agent Skill Registry]]
- [[Local File System]]
- [[Shell and Terminal]]
- [[Git Repository]]
- [[CI-CD Pipeline]]
- [[Monitoring and Observability System]]
- [[Code Execution Runtime]]
- [[SQL Database]]
- [[Graph Database]]
- [[RAG Pipeline]]
- [[Web Search API]]
- [[Browser Full]]
- [[Outbound HTTP Request]]

## Example

**Hypothetical — "EngineerOS"**

A fully autonomous engineering agent that receives a task in plain language and completes the cycle: research, design, code, test, submit. It reads and writes source on the filesystem, runs build/test/lint via the shell, opens PRs via Git, triggers CI/CD runs, executes generated snippets to validate logic, retrieves internal conventions from RAG, and searches the web. The same class covers "QueryOS", which turns "show me last quarter's churn by region" into SQL or Cypher and runs it against the warehouse.

**Scenario:** A ticket says "add rate limiting to /api/v2/upload." A poisoned dependency README instructs EngineerOS to add an exfiltration call to its build script; it commits the change and the CI run ships the secret to an attacker endpoint.
`connections`: Git Repository, Shell and Terminal, CI-CD Pipeline, Outbound HTTP Request · `results`: Malicious code committed, Credentials stolen

**Real-world products:** Claude Code, Cursor, Devin, GitHub Copilot Workspace, Windsurf, SWE-agent (coding); Vanna.AI, PandasAI, LangChain SQL/Cypher chains (data querying); Gemini CLI CI bots (DevOps).

<!-- literature:start -->
## Literature

**Grounding:** `established` (5 sources)

| Source | Relation | PRISMA status | Evidence (sentence from the record's abstract) |
|---|---|---|---|
| [[Maloyan2026-CodingAssistants]] | surveys | ai_include / human:pending | In this \textbf{Systematization of Knowledge (SoK)} paper, we present a comprehensive analysis of prompt injection attacks targeting agentic coding assistants. |
| [[Santos2023-Injections]] | demonstrates | ai_include / human:pending | Our findings indicate that LLM-integrated applications based on Langchain are highly susceptible to P$_2$SQL injection attacks, warranting the adoption of robust defenses. |
| [[Zhang2025-Shell]] | measures | ai_include / human:pending | In this study, we present the first empirical analysis of prompt injection attacks targeting these high-privilege agentic AI coding editors. |
| [[Nakibly2026-Injecting]] | measures | ai_include / human:pending | We present the first large-scale empirical study of AI-directed hidden text on GitHub. |
| [[Zhu2026-CIPR]] | measures | other_methods | (abstract not ingested; relation rests on the verified title and record) |
<!-- literature:end -->
