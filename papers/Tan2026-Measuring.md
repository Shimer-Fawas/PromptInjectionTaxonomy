---
type: paper
citekey: Tan2026-Measuring
title: "Measuring Real-World Prompt Injection Attacks in LLM-based Resume Screening"
authors: ["Zhen Tan", "Mohan Zhang", "Neil Zhenqiang Gong", "Yuqi Jia", "Dawn Song", "Tianlong Chen", "Steven Jiang"]
year: 2026
venue: "USENIX Security Symposium"
doi: "10.48550/arxiv.2605.28999"
arxiv: "2605.28999"
url: "https://www.usenix.org/conference/usenixsecurity26/presentation/zhang-mohan"
source_kind: academic
peer_reviewed_heuristic: true
prisma_route: database_search
prisma_record_no: 713
prisma_ai_screen: include
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Tan et al. 2026.** Measuring Real-World Prompt Injection Attacks in LLM-based Resume Screening. USENIX Security Symposium. arXiv:2605.28999. doi:10.48550/arxiv.2605.28999

**PRISMA AI screen (include):** Measures real-world prompt injection in resumes.

## Abstract (from the PRISMA record)

LLMs are vulnerable to prompt injection attacks. However, this vulnerability has been primarily demonstrated conceptually in academic studies or through a few anecdotal case studies. Its prevalence and impact in real-world LLM-based applications are largely unexplored. In this work, we present the first systematic study of prompt-injection attacks in a widely used application: LLM-based resume screening. Our analysis is based on approximately 200K real-world resumes collected over multiple years by hireEZ. We first design tailored methods to detect prompt injection in resumes. Manual validation on a small-scale dataset demonstrates that our detectors achieve high precision and outperform state-of-the-art general-purpose detectors. We then apply our detector to the full resume dataset and conduct a comprehensive measurement study of real-world prompt injection attacks. Our analysis reveals several intriguing findings: approximately 1% of resumes contain hidden prompt injections; the prevalence of such injected resumes has increased noticeably over the past one to two years; and more than 90% of injected prompts do not use explicit instructions. These results provide the first evidence of large-scale prompt injection in real-world LLM-based applications and lay the groundwork for future studies to understand and mitigate such attacks.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[5 Content Ingestion and Analysis]] | deployment_context | measures | In this work, we present the first systematic study of prompt-injection attacks in a widely used application: LLM-based resume screening. |
| [[HRMS HCM System]] | external_connection | related | In this work, we present the first systematic study of prompt-injection attacks in a widely used application: LLM-based resume screening. |
| [[Résumé Hidden-Text Injection against AI Hiring Screeners]] | incident | primary-publication | In this work, we present the first systematic study of prompt-injection attacks in a widely used application: LLM-based resume screening. |
| [[Human Resources and Recruiting]] | industry | measures | In this work, we present the first systematic study of prompt-injection attacks in a widely used application: LLM-based resume screening. |
<!-- literature:end -->

<!-- user-notes -->
## Notes
