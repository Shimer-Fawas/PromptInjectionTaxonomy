---
type: paper
citekey: Li2023-Attack
title: "Prompt Injection attack against LLM-integrated Applications"
authors: ["Yuekang Li", "Yepang Liu", "Yan Zheng", "Kailong Wang", "Gelei Deng", "Tianwei Zhang", "Yi Liu", "Yang Liu", "Haoyu Wang"]
year: 2023
venue: "CoRR"
doi: "10.48550/arxiv.2306.05499"
arxiv: "2306.05499"
url: "https://doi.org/10.48550/ARXIV.2306.05499"
source_kind: academic
peer_reviewed_heuristic: false
prisma_route: database_search
prisma_record_no: 1956
prisma_ai_screen: include
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Li et al. 2023.** Prompt Injection attack against LLM-integrated Applications. CoRR. arXiv:2306.05499. doi:10.48550/arxiv.2306.05499

**PRISMA AI screen (include):** Black-box prompt injection attack on real LLM-integrated applications.

## Abstract (from the PRISMA record)

Large Language Models (LLMs), renowned for their superior proficiency in language comprehension and generation, stimulate a vibrant ecosystem of applications around them. However, their extensive assimilation into various services introduces significant security risks. This study deconstructs the complexities and implications of prompt injection attacks on actual LLM-integrated applications. Initially, we conduct an exploratory analysis on ten commercial applications, highlighting the constraints of current attack strategies in practice. Prompted by these limitations, we subsequently formulate HouYi, a novel black-box prompt injection attack technique, which draws inspiration from traditional web injection attacks. HouYi is compartmentalized into three crucial elements: a seamlessly-incorporated pre-constructed prompt, an injection prompt inducing context partition, and a malicious payload designed to fulfill the attack objectives. Leveraging HouYi, we unveil previously unknown and severe attack outcomes, such as unrestricted arbitrary LLM usage and uncomplicated application prompt theft. We deploy HouYi on 36 actual LLM-integrated applications and discern 31 applications susceptible to prompt injection. 10 vendors have validated our discoveries, including Notion, which has the potential to impact millions of users. Our investigation illuminates both the possible risks of prompt injection attacks and the possible tactics for mitigation.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[1 Conversational Assistant]] | deployment_context | defines | Large Language Models (LLMs), renowned for their superior proficiency in language comprehension and generation, stimulate a vibrant ecosystem of applications around them. |
<!-- literature:end -->

<!-- user-notes -->
## Notes
