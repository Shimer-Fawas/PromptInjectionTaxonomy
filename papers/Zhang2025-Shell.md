---
type: paper
citekey: Zhang2025-Shell
title: "\"Your AI, My Shell\": Demystifying Prompt Injection Attacks on Agentic AI Coding Editors"
authors: ["Ting Zhang", "Yanjie Zhao", "Yunbo Lyu", "Haoyu Wang", "David Lo", "Yue Liu"]
year: 2025
venue: "CoRR"
doi: "10.48550/arxiv.2509.22040"
arxiv: "2509.22040"
url: "https://doi.org/10.48550/ARXIV.2509.22040"
source_kind: academic
peer_reviewed_heuristic: false
prisma_route: database_search
prisma_record_no: 1318
prisma_ai_screen: include
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Zhang et al. 2025.** "Your AI, My Shell": Demystifying Prompt Injection Attacks on Agentic AI Coding Editors. CoRR. arXiv:2509.22040. doi:10.48550/arxiv.2509.22040

**PRISMA AI screen (include):** Empirical analysis of prompt injection attacks on coding editors.

## Abstract (from the PRISMA record)

Agentic AI coding editors driven by large language models have recently become more popular due to their ability to improve developer productivity during software development. Modern editors such as Cursor are designed not just for code completion, but also with more system privileges for complex coding tasks (e.g., run commands in the terminal, access development environments, and interact with external systems). While this brings us closer to the "fully automated programming" dream, it also raises new security concerns. In this study, we present the first empirical analysis of prompt injection attacks targeting these high-privilege agentic AI coding editors. We show how attackers can remotely exploit these systems by poisoning external development resources with malicious instructions, effectively hijacking AI agents to run malicious commands, turning "your AI" into "attacker's shell". To perform this analysis, we implement AIShellJack, an automated testing framework for assessing prompt injection vulnerabilities in agentic AI coding editors. AIShellJack contains 314 unique attack payloads that cover 70 techniques from the MITRE ATT&CK framework. Using AIShellJack, we conduct a large-scale evaluation on GitHub Copilot and Cursor, and our evaluation results show that attack success rates can reach as high as 84% for executing malicious commands. Moreover, these attacks are proven effective across a wide range of objectives, ranging from initial access and system discovery to credential theft and data exfiltration.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[2 Code and Data Agent]] | deployment_context | measures | In this study, we present the first empirical analysis of prompt injection attacks targeting these high-privilege agentic AI coding editors. |
| [[Shell and Terminal]] | external_connection | demonstrates | We show how attackers can remotely exploit these systems by poisoning external development resources with malicious instructions, effectively hijacking AI agents to run malicious commands, turning "your AI" into "attacker's shell". |
| [[AIShellJack — Coding Rule File Injection against GitHub Copilot and Cursor]] | incident | primary-publication | Using AIShellJack, we conduct a large-scale evaluation on GitHub Copilot and Cursor, and our evaluation results show that attack success rates can reach as high as 84% for executing malicious commands. |
| [[CVE-2025-53773 — GitHub Copilot Code Comment RCE]] | incident | related | Using AIShellJack, we conduct a large-scale evaluation on GitHub Copilot and Cursor, and our evaluation results show that attack success rates can reach as high as 84% for executing malicious commands. |
| [[Cursor IDE CurXecute and MCPoison — CVE-2025-54135 CVE-2025-54136]] | incident | related | In this study, we present the first empirical analysis of prompt injection attacks targeting these high-privilege agentic AI coding editors. |
| [[GitHub Copilot YOLO Mode]] | incident | related | Using AIShellJack, we conduct a large-scale evaluation on GitHub Copilot and Cursor, and our evaluation results show that attack success rates can reach as high as 84% for executing malicious commands. |
| [[Software and Developer Tooling]] | industry | measures | In this study, we present the first empirical analysis of prompt injection attacks targeting these high-privilege agentic AI coding editors. |
| [[Configuration altered]] | result | demonstrates | — |
<!-- literature:end -->

<!-- user-notes -->
## Notes
