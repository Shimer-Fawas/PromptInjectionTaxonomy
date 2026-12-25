---
type: paper
citekey: Santos2023-Injections
title: "From Prompt Injections to SQL Injection Attacks: How Protected is Your LLM-Integrated Web Application?"
authors: ["Nuno Santos", "Rodrigo Pedro", "Daniel Castro", "Paulo Carreira"]
year: 2023
venue: "CoRR"
doi: "10.48550/arxiv.2308.01990"
arxiv: "2308.01990"
url: "https://doi.org/10.48550/ARXIV.2308.01990"
source_kind: academic
peer_reviewed_heuristic: false
prisma_route: database_search
prisma_record_no: 1947
prisma_ai_screen: include
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Santos et al. 2023.** From Prompt Injections to SQL Injection Attacks: How Protected is Your LLM-Integrated Web Application?. CoRR. arXiv:2308.01990. doi:10.48550/arxiv.2308.01990

**PRISMA AI screen (include):** Examines prompt-to-SQL injections originating from prompt injection in LLM-integrated applications, with defenses.

## Abstract (from the PRISMA record)

Large Language Models (LLMs) have found widespread applications in various domains, including web applications, where they facilitate human interaction via chatbots with natural language interfaces. Internally, aided by an LLM-integration middleware such as Langchain, user prompts are translated into SQL queries used by the LLM to provide meaningful responses to users. However, unsanitized user prompts can lead to SQL injection attacks, potentially compromising the security of the database. Despite the growing interest in prompt injection vulnerabilities targeting LLMs, the specific risks of generating SQL injection attacks through prompt injections have not been extensively studied. In this paper, we present a comprehensive examination of prompt-to-SQL (P$_2$SQL) injections targeting web applications based on the Langchain framework. Using Langchain as our case study, we characterize P$_2$SQL injections, exploring their variants and impact on application security through multiple concrete examples. Furthermore, we evaluate 7 state-of-the-art LLMs, demonstrating the pervasiveness of P$_2$SQL attacks across language models. Our findings indicate that LLM-integrated applications based on Langchain are highly susceptible to P$_2$SQL injection attacks, warranting the adoption of robust defenses. To counter these attacks, we propose four effective defense techniques that can be integrated as extensions to the Langchain framework. We validate the defenses through an experimental evaluation with a real-world use case application.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[2 Code and Data Agent]] | deployment_context | demonstrates | Our findings indicate that LLM-integrated applications based on Langchain are highly susceptible to P$_2$SQL injection attacks, warranting the adoption of robust defenses. |
| [[SQL Database]] | external_connection | defines | In this paper, we present a comprehensive examination of prompt-to-SQL (P$_2$SQL) injections targeting web applications based on the Langchain framework. |
<!-- literature:end -->

<!-- user-notes -->
## Notes
