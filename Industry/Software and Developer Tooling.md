---
type: industry
aliases: [Software, Developer Tools, DevTools, IT, DevOps, Software Engineering]
tags: [industry]
grounding: established
sources: ["[[Gong2026-Package]]", "[[Nakibly2026-Injecting]]", "[[Zhang2025-Shell]]"]
---
Deployments whose domain is software engineering and IT operations — coding agents, IDEs, code review, CI/CD, MCP/plugin ecosystems, and the developer supply chain. The single largest incident cluster in the corpus. The content the injection acts on is repositories, secrets, build pipelines, and package registries.

## Sector profile
- **Characteristic data:** source code, API keys / tokens / credentials, CI secrets, private repos, IaC/config.
- **Regulatory regime:** generally none statutory; governed by supply-chain integrity (SLSA), org security policy.
- **Distinctive stakes:** code execution and supply-chain blast radius — a poisoned skill or CI step compromises everyone downstream.

## Boundary rule — read before assigning
Use for products whose *job* is software work (Copilot, Cursor, Claude Code, Amazon Q Developer, LangChain/PandasAI/Vanna apps, PromptPwnd/CI cases, OpenClaw/OpenHands, ToxicSkills, Devin). This is the deployment's domain, independent of `deployment_context` — a coding agent is `2 Code and Data Agent`, and its industry here. A coding agent deployed *inside* a bank to work on trading systems is [[Financial Services]] if the incident frames it that way; otherwise a general dev tool is this.

<!-- literature:start -->
## Literature

**Grounding:** `established` (3 sources)

| Source | Relation | PRISMA status | Evidence (sentence from the record's abstract) |
|---|---|---|---|
| [[Gong2026-Package]] | demonstrates | ai_include / human:pending | To bridge this gap, we introduce the package hallucination attack, where an attacker injects malicious prompts into benign rule files to induce coding agents to replace legitimate dependencies with attacker-controlled packages. |
| [[Nakibly2026-Injecting]] | measures | ai_include / human:pending | We present the first large-scale empirical study of AI-directed hidden text on GitHub. |
| [[Zhang2025-Shell]] | measures | ai_include / human:pending | In this study, we present the first empirical analysis of prompt injection attacks targeting these high-privilege agentic AI coding editors. |
<!-- literature:end -->
