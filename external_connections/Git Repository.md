---
type: external_connection
aliases:
  - GitHub
  - GitLab
  - Bitbucket
  - version control
  - source code repo
  - PR API
tags:
  - external-connection
canvas-edges: []
grounding: established
sources: ["[[Shumailov2026-Gitinject]]", "[[Nakibly2026-Injecting]]", "[[Zhu2026-CIPR]]"]
---

Hosted version control system providing programmatic access to source code, pull requests, issues, comments, and CI/CD integration. All text surfaces in the repo — issue bodies, PR descriptions, commit messages, code comments — are untrusted input.

## Agent Operations
- Read and write source code files
- Create, review, and merge pull requests
- Comment on issues and pull requests
- Push commits and manage branches
- Read CI/CD pipeline logs and test output
- Analyze diffs and suggest or apply code changes
- Respond to code review feedback autonomously

## Injection Surface
PR descriptions, issue comments, commit messages, and code review threads are all attacker-writable content the agent reads and acts on. A malicious PR description can redirect a code review agent to approve dangerous changes; a poisoned issue comment can cause an auto-fix agent to introduce backdoors. Write access enables supply chain attacks — manipulating the agent into merging malicious dependencies or code affects all downstream consumers.

## Products
- GitHub API
- GitLab API
- Bitbucket API
- Azure DevOps Repos

## Deployed Agents
- GitHub Copilot for code review
- Devin
- SWE-agent
- OpenHands
- Claude Code with GitHub MCP
- Cursor with Git integration
- Automated PR review and auto-fix assistants
- Issue auto-triage bots

<!-- literature:start -->
## Literature

**Grounding:** `established` (3 sources)

| Source | Relation | PRISMA status | Evidence (sentence from the record's abstract) |
|---|---|---|---|
| [[Shumailov2026-Gitinject]] | demonstrates | ai_include / human:pending | We present GitInject, an open-source framework for evaluating prompt injection in live GitHub Actions workflows. |
| [[Nakibly2026-Injecting]] | measures | ai_include / human:pending | We present the first large-scale empirical study of AI-directed hidden text on GitHub. |
| [[Zhu2026-CIPR]] | measures | other_methods | (abstract not ingested; relation rests on the verified title and record) |
<!-- literature:end -->
