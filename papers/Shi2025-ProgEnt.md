---
type: paper
citekey: Shi2025-ProgEnt
title: "Progent: Securing AI Agents with Privilege Control"
authors: ["Tianneng Shi", "Jingxuan He", "Zhun Wang", "Hongwei Li", "Linyu Wu", "Wenbo Guo", "Dawn Song"]
year: 2025
venue: "arXiv"
doi: "10.48550/arxiv.2504.11703"
arxiv: "2504.11703"
url: "http://arxiv.org/abs/2504.11703v3"
source_kind: academic
peer_reviewed_heuristic: false
prisma_route: database_search
prisma_record_no: 1619
prisma_ai_screen: needs_human
prisma_human_decision: pending
in_references_bib: true
tags: [paper]
---
<!-- literature:start -->
**Shi et al. 2025.** Progent: Securing AI Agents with Privilege Control. arXiv. arXiv:2504.11703. doi:10.48550/arxiv.2504.11703

**PRISMA AI screen (needs_human):** Privilege-control defense for agents against indirect prompt injection.

## Abstract (from the PRISMA record)

AI agents interact with external environments through tool calls, exposing them to attacks like indirect prompt injection that can trigger unauthorized actions. Securing these agents is challenging: they behave autonomously and probabilistically, security requirements evolve depending on the user's task and execution state, and there is an inherent tradeofff between security and utility. In this work, we introduce Progent, a novel framework that secures AI agents via privilege control. Progent represents privilege as a security policy consisting of symbolic rules over tool names and arguments. These rules specify which tool calls are allowed for task completion and which unnecessary ones are blocked for security. Every tool call is checked against such a policy through a deterministic procedure, enforcing the principle of least privilege. To handle diverse user tasks and evolving execution contexts, an LLM automatically generates the initial policy from the user's task and updates it during execution as new information arrives. Each proposed update is determined by an SMT solver to be either a narrowing (applied automatically) or an expansion (requiring explicit approval), ensuring that the agent's effective action space can only shrink without approval (monotonic confinement). This deterministic update mechanism preserves utility and prevents silent privilege escalation, even when adversarial inputs are present. Our evaluation on popular benchmarks (i.e., AgentDojo and ASB) shows that Progent significantly reduces attack success rates while maintaining high utility. We further validate Progent's practicality by showcasing its effectiveness in real-world agent frameworks such as LangChain and OpenAI Agents SDK.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[Least-Privilege Access Scoping]] | prevention_methodology | proposes-defence | In this work, we introduce Progent, a novel framework that secures AI agents via privilege control. |
<!-- literature:end -->

<!-- user-notes -->
## Notes
