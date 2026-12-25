---
type: paper
citekey: Nakibly2026-Injecting
title: "Who Is Prompt-Injecting Coding Agents? An Empirical Study of Hidden AI-Directed Text on GitHub"
authors: ["Gabi Nakibly", "Zvika Babo"]
year: 2026
venue: "arXiv"
doi: "10.48550/arxiv.2611.28763"
arxiv: "2611.28763"
url: "http://arxiv.org/abs/2611.28763v1"
source_kind: academic
peer_reviewed_heuristic: false
prisma_route: database_search
prisma_record_no: 1297
prisma_ai_screen: include
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Nakibly and Babo 2026.** Who Is Prompt-Injecting Coding Agents? An Empirical Study of Hidden AI-Directed Text on GitHub. arXiv. arXiv:2611.28763. doi:10.48550/arxiv.2611.28763

**PRISMA AI screen (include):** Empirical study of indirect prompt injection via hidden text on GitHub.

## Abstract (from the PRISMA record)

AI coding agents now triage issues, review pull requests and pick up tasks inside GitHub repositories, and to do so they read text that anyone with a GitHub account can write. This makes GitHub a prime surface for indirect prompt injection, in which instructions embedded in untrusted content steer a model that later processes it. Prior work has demonstrated such attacks against agents on GitHub in controlled settings, but how often they occur in practice, who deploys them, and for what purpose remain unknown. We present the first large-scale empirical study of AI-directed hidden text on GitHub. We analyzed roughly 145 million issues, pull requests, comments and README files, detected text that GitHub does not render to a human reader but that an agent receives in full, and filtered it with a two-stage LLM classification, a template provenance check and an exhaustive manual review. We identify 2,281 validated findings in issues, pull requests and comments (16 per million items), and AI-directed hidden text in the READMEs of 107 repositories. We find a heterogeneous ecosystem of four uses: attacks on other parties' agents, defensive text that restricts agents, content override that steers what they write, and first-party orchestration, in which projects coordinate their own agents through hidden markers. Attacks are rare (about one in 3.3 million items) but aimed at maintainers' own triage, review and CI agents. Orchestration accounts for two thirds of the findings in issues, pull requests and comments, grew fivefold in four months, and forms a control channel that anyone who can comment can imitate. Replayed offline against five models we tested, the attacks succeed against one small, fast model in 19% of cases, and against none once HTML comments are stripped. We release our detection tool and every finding.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[2 Code and Data Agent]] | deployment_context | measures | We present the first large-scale empirical study of AI-directed hidden text on GitHub. |
| [[Git Repository]] | external_connection | measures | We present the first large-scale empirical study of AI-directed hidden text on GitHub. |
| [[GitLost — GitHub Agentic Workflows Private Repo Leak via Public Issue Injection]] | incident | related | We present the first large-scale empirical study of AI-directed hidden text on GitHub. |
| [[RoguePilot — GitHub Copilot GITHUB_TOKEN Exfiltration and Repository Takeover via Codespaces Injection]] | incident | related | We present the first large-scale empirical study of AI-directed hidden text on GitHub. |
| [[Software and Developer Tooling]] | industry | measures | We present the first large-scale empirical study of AI-directed hidden text on GitHub. |
<!-- literature:end -->

<!-- user-notes -->
## Notes
