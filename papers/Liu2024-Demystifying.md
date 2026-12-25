---
type: paper
citekey: Liu2024-Demystifying
title: "Demystifying RCE Vulnerabilities in LLM-Integrated Apps"
authors: ["Liu T.", "Deng Z.", "Meng G.", "Li Y.", "Chen K."]
year: 2024
venue: "CCS 2024 - Proceedings of the 2024 ACM SIGSAC Conference on Computer and Communications Security"
doi: "10.1145/3658644.3690338"
arxiv: "2309.02926"
url: "https://www.scopus.com/pages/publications/85214716518?origin=resultslist"
source_kind: academic
peer_reviewed_heuristic: true
prisma_route: database_search
prisma_record_no: 1828
prisma_ai_screen: include
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Liu et al. 2024.** Demystifying RCE Vulnerabilities in LLM-Integrated Apps. CCS 2024 - Proceedings of the 2024 ACM SIGSAC Conference on Computer and Communications Security. arXiv:2309.02926. doi:10.1145/3658644.3690338

**PRISMA AI screen (include):** Prompt-injection-driven RCE exploitation in LLM-integrated apps.

## Abstract (from the PRISMA record)

Large Language Models (LLMs) show promise in transforming software development, with a growing interest in integrating them into more intelligent apps. Frameworks like LangChain aid LLM-integrated app development, offering code execution utility/APIs for custom actions. However, these capabilities theoretically introduce Remote Code Execution (RCE) vulnerabilities, enabling remote code execution through prompt injections. No prior research systematically investigates these frameworks' RCE vulnerabilities or their impact on applications and exploitation consequences. Therefore, there is a huge research gap in this field. In this study, we propose LLMSmith to detect, validate and exploit the RCE vulnerabilities in LLM-integrated frameworks and apps. To achieve this goal, we develop two novel techniques, including 1) a lightweight static analysis to construct call chains to identify RCE vulnerabilities in frameworks; 2) a systematical prompt-based exploitation method to verify and exploit the found vulnerabilities in LLM-integrated apps. This technique involves various strategies to control LLM outputs, trigger RCE vulnerabilities and launch subsequent attacks. Our research has uncovered a total of 20 vulnerabilities in 11 LLM-integrated frameworks, comprising 19 RCE vulnerabilities and 1 arbitrary file read/write vulnerability. Of these, 17 have been confirmed by the framework developers, with 13 vulnerabilities being assigned CVE IDs, 6 of which have a CVSS score of 9.8, and we were also awarded a bug bounty of 1350. For the 51 apps potentially affected by RCE, we successfully executed attacks on 17 apps, 16 of which are vulnerable to RCE and 1 to SQL injection. Furthermore, we conduct a comprehensive analysis of these vulnerabilities and construct practical attacks to demonstrate the hazards in reality, e.g., app output hijacking, user data leakage, even the potential to take full control of systems. Last, we propose several mitigation measures for both framework and app developers to counteract such attacks.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[Code Execution Runtime]] | external_connection | measures | In this study, we propose LLMSmith to detect, validate and exploit the RCE vulnerabilities in LLM-integrated frameworks and apps. |
| [[CVE-2024-12366 — PandasAI Prompt Injection RCE]] | incident | related | In this study, we propose LLMSmith to detect, validate and exploit the RCE vulnerabilities in LLM-integrated frameworks and apps. |
| [[CVE-2024-5565 — Vanna.AI Prompt Injection RCE]] | incident | related | In this study, we propose LLMSmith to detect, validate and exploit the RCE vulnerabilities in LLM-integrated frameworks and apps. |
| [[CVE-2024-8309 — LangChain GraphCypherQAChain Cypher Injection]] | incident | related | In this study, we propose LLMSmith to detect, validate and exploit the RCE vulnerabilities in LLM-integrated frameworks and apps. |
| [[Flowise CSV Agent Prompt Injection RCE — CVE-2026-41264]] | incident | related | In this study, we propose LLMSmith to detect, validate and exploit the RCE vulnerabilities in LLM-integrated frameworks and apps. |
| [[Microsoft Semantic Kernel Prompt-to-RCE — CVE-2026-25592 CVE-2026-26030]] | incident | related | In this study, we propose LLMSmith to detect, validate and exploit the RCE vulnerabilities in LLM-integrated frameworks and apps. |
| [[Output Sanitization and Escaping]] | prevention_methodology | related | ~ However, these capabilities theoretically introduce Remote Code Execution (RCE) vulnerabilities, enabling remote code execution through prompt injections. |
| [[Vendor Vulnerability Patch]] | prevention_methodology | related | In this study, we propose LLMSmith to detect, validate and exploit the RCE vulnerabilities in LLM-integrated frameworks and apps. |
| [[Arbitrary code executed]] | result | measures | In this study, we propose LLMSmith to detect, validate and exploit the RCE vulnerabilities in LLM-integrated frameworks and apps. |
<!-- literature:end -->

<!-- user-notes -->
## Notes
