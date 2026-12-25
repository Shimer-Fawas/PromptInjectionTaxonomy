---
type: paper
citekey: Shumailov2026-Gitinject
title: "GitInject: Real-World Prompt Injection Attacks in AI-Powered CI/CD Pipelines"
authors: ["Ilia Shumailov", "Umid Suleymanov", "Jafar Isbarov", "Murat Kantarcioglu"]
year: 2026
venue: "CoRR"
doi: "10.48550/arxiv.2606.09935"
arxiv: "2606.09935"
url: "https://doi.org/10.48550/ARXIV.2606.09935"
source_kind: academic
peer_reviewed_heuristic: false
prisma_route: database_search
prisma_record_no: 548
prisma_ai_screen: include
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Shumailov et al. 2026.** GitInject: Real-World Prompt Injection Attacks in AI-Powered CI/CD Pipelines. CoRR. arXiv:2606.09935. doi:10.48550/arxiv.2606.09935

**PRISMA AI screen (include):** Prompt injection attacks in CI/CD agents.

## Abstract (from the PRISMA record)

AI agents are increasingly embedded in continuous integration and continuous delivery (CI/CD) workflows to autonomously review pull requests, triage issues, and maintain codebases. We study fully automated configurations in which external contributions invoke agents without prior human approval. Because these agents ingest untrusted content while operating with repository credentials and tools, prompt injection can have software supply chain consequences. We present GitInject, an open-source framework for evaluating prompt injection in live GitHub Actions workflows. Unlike benchmarks that simulate tool calls, GitInject provisions ephemeral repositories and executes actual workflows, exposing platform semantics such as sandbox constraints, credential handling, and permission boundaries. We use GitInject to evaluate eleven named attack scenarios across five workflows from four AI providers, covering configuration-file injection, credential exfiltration, judgment manipulation, and availability. Every provider is susceptible to at least one high-severity attack in the tested configurations. The most consequential vulnerabilities are structural: attacker-controlled configuration files from an unmerged contribution are loaded as operator-level instructions, allowing the agent--infrastructure interaction to expose credentials or corrupt review judgments. Two configuration-file attacks replicate on GitLab and Hugging Face as well as GitHub. We evaluate workflow-level countermeasures and show their coverage and utility tradeoffs. We release GitInject and all attack scenarios.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[CI-CD Pipeline]] | external_connection | demonstrates | We present GitInject, an open-source framework for evaluating prompt injection in live GitHub Actions workflows. |
| [[Git Repository]] | external_connection | demonstrates | We present GitInject, an open-source framework for evaluating prompt injection in live GitHub Actions workflows. |
| [[Claude Code GitHub Action — procfs environ API Key Exfiltration via Unsandboxed Read Tool]] | incident | related | We present GitInject, an open-source framework for evaluating prompt injection in live GitHub Actions workflows. |
| [[Clinejection — Cline CI Triage Bot Supply Chain Attack]] | incident | related | We present GitInject, an open-source framework for evaluating prompt injection in live GitHub Actions workflows. |
| [[Comment and Control — Prompt Injection and API Key Theft in Claude Code, Gemini CLI, and GitHub Copilot]] | incident | related | We present GitInject, an open-source framework for evaluating prompt injection in live GitHub Actions workflows. |
| [[Gemini CLI TrustIssues — GitHub Issue Injection to Repository Token Theft — GHSA-wpqr-6v78-jr5g]] | incident | related | We present GitInject, an open-source framework for evaluating prompt injection in live GitHub Actions workflows. |
| [[PromptPwnd — CI-CD Pipeline Prompt Injection via AI Coding Agents]] | incident | related | We present GitInject, an open-source framework for evaluating prompt injection in live GitHub Actions workflows. |
| [[Credentials stolen]] | result | demonstrates | ~ We use GitInject to evaluate eleven named attack scenarios across five workflows from four AI providers, covering configuration-file injection, credential exfiltration, judgment manipulation, and availability. |
<!-- literature:end -->

<!-- user-notes -->
## Notes
