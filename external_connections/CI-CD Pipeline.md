---
type: external_connection
aliases:
  - GitHub Actions
  - Jenkins
  - CircleCI
  - GitLab CI
  - continuous integration
  - build system
tags:
  - external-connection
canvas-edges: []
grounding: established
sources: ["[[Shumailov2026-Gitinject]]", "[[Wang2026-AWI]]"]
---

Automated build, test, and deployment infrastructure that executes code in response to repository events. Gives agents access to production deployment workflows, environment secrets, and build artifact history.

## Agent Operations
- Read build and test logs
- Trigger pipeline runs and individual jobs
- Create or modify pipeline configuration files (YAML)
- Manage environment variables and deployment secrets
- Approve or reject deployment gates
- Interpret test failure output and suggest fixes
- Monitor deployment status and rollback triggers

## Injection Surface
Pipeline-adjacent text is the attack surface: build logs, test output, commit messages, and pipeline config files are all writable by code contributors and readable by agents. A malicious commit that writes instructions into a test log or pipeline YAML can redirect an agent — causing it to approve a deploy, expose secrets, or modify configs. Agents with pipeline write access can introduce supply chain compromises by modifying deployment scripts.

## Products
- GitHub Actions
- GitLab CI/CD
- CircleCI
- Jenkins
- Azure DevOps Pipelines
- Buildkite
- Argo CD

## Deployed Agents
- DevOps automation agents
- Auto-fix-and-deploy agents
- AIOps platforms analyzing pipeline failures
- Atlassian Rovo with CI integration
- Enterprise platform engineering assistants

<!-- literature:start -->
## Literature

**Grounding:** `established` (2 sources)

| Source | Relation | PRISMA status | Evidence (sentence from the record's abstract) |
|---|---|---|---|
| [[Shumailov2026-Gitinject]] | demonstrates | ai_include / human:pending | We present GitInject, an open-source framework for evaluating prompt injection in live GitHub Actions workflows. |
| [[Wang2026-AWI]] | demonstrates | other_methods | (abstract not ingested; relation rests on the verified title and record) |
<!-- literature:end -->
