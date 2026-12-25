---
type: paper
citekey: Triedman2025-Multi
title: "Multi-Agent Systems Execute Arbitrary Malicious Code"
authors: ["Harold Triedman", "Rishi Jha", "Vitaly Shmatikov"]
year: 2025
venue: "arXiv"
doi: "10.48550/arxiv.2503.12188"
arxiv: "2503.12188"
url: "http://arxiv.org/abs/2503.12188v2"
source_kind: academic
peer_reviewed_heuristic: false
prisma_route: database_search
prisma_record_no: 1584
prisma_ai_screen: include
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Triedman et al. 2025.** Multi-Agent Systems Execute Arbitrary Malicious Code. arXiv. arXiv:2503.12188. doi:10.48550/arxiv.2503.12188

**PRISMA AI screen (include):** Shows adversarial content hijacking multi-agent systems, closely related to indirect prompt injection.

## Abstract (from the PRISMA record)

Multi-agent systems coordinate LLM-based agents to perform tasks on users' behalf. In real-world applications, multi-agent systems will inevitably interact with untrusted inputs, such as malicious Web content, files, email attachments, and more. Using several recently proposed multi-agent frameworks as concrete examples, we demonstrate that adversarial content can hijack control and communication within the system to invoke unsafe agents and functionalities. This results in a complete security breach, up to execution of arbitrary malicious code on the user's device or exfiltration of sensitive data from the user's containerized environment. For example, when agents are instantiated with GPT-4o, Web-based attacks successfully cause the multi-agent system execute arbitrary malicious code in 58-90\% of trials (depending on the orchestrator). In some model-orchestrator configurations, the attack success rate is 100\%. We also demonstrate that these attacks succeed even if individual agents are not susceptible to direct or indirect prompt injection, and even if they refuse to perform harmful actions. We hope that these results will motivate development of trust and security models for multi-agent systems before they are widely deployed.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[Agent delegation abuse]] | attack_type | demonstrates | Using several recently proposed multi-agent frameworks as concrete examples, we demonstrate that adversarial content can hijack control and communication within the system to invoke unsafe agents and functionalities. |
| [[ServiceNow Now Assist Second-Order Agent-to-Agent Prompt Injection]] | incident | related | Using several recently proposed multi-agent frameworks as concrete examples, we demonstrate that adversarial content can hijack control and communication within the system to invoke unsafe agents and functionalities. |
| [[Arbitrary code executed]] | result | demonstrates | ~ For example, when agents are instantiated with GPT-4o, Web-based attacks successfully cause the multi-agent system execute arbitrary malicious code in 58-90\% of trials (depending on the orchestrator). |
| [[Malicious code committed]] | result | demonstrates | ~ This results in a complete security breach, up to execution of arbitrary malicious code on the user's device or exfiltration of sensitive data from the user's containerized environment. |
<!-- literature:end -->

<!-- user-notes -->
## Notes
