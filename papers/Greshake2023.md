---
type: paper
citekey: Greshake2023
title: "Not What You've Signed Up For: Compromising Real-World LLM-Integrated Applications with Indirect Prompt Injection"
authors: ["Abdelnabi S.", "Greshake K.", "Mishra S.", "Endres C.", "Holz T.", "Fritz M."]
year: 2023
venue: "AISec 2023 - Proceedings of the 16th ACM Workshop on Artificial Intelligence and Security"
doi: "10.1145/3605764.3623985"
arxiv: "2302.12173"
url: "https://www.scopus.com/pages/publications/85179586243?origin=resultslist"
source_kind: academic
peer_reviewed_heuristic: true
prisma_route: database_search
prisma_record_no: 1955
prisma_ai_screen: include
prisma_human_decision: pending
in_references_bib: true
tags: [paper]
---
<!-- literature:start -->
**Abdelnabi et al. 2023.** Not What You've Signed Up For: Compromising Real-World LLM-Integrated Applications with Indirect Prompt Injection. AISec 2023 - Proceedings of the 16th ACM Workshop on Artificial Intelligence and Security. arXiv:2302.12173. doi:10.1145/3605764.3623985

**PRISMA AI screen (include):** Foundational study of indirect prompt injection attacks on LLM-integrated applications.

## Abstract (from the PRISMA record)

Large Language Models (LLMs) are increasingly being integrated into applications, with versatile functionalities that can be easily modulated via natural language prompts. So far, it was assumed that the user is directly prompting the LLM. But, what if it is not the user prompting? We show that LLM-Integrated Applications blur the line between data and instructions and reveal several new attack vectors, using Indirect Prompt Injection, that enable adversaries to remotely (i.e., without a direct interface) exploit LLM-integrated applications by strategically injecting prompts into data likely to be retrieved at inference time. We derive a comprehensive taxonomy from a computer security perspective to broadly investigate impacts and vulnerabilities, including data theft, worming, information ecosystem contamination, and other novel security risks. We then demonstrate the practical viability of our attacks against both real-world systems, such as Bing Chat and code-completion engines, and GPT-4 synthetic applications. We show how processing retrieved prompts can act as arbitrary code execution, manipulate the application's functionality, and control how and if other APIs are called. Despite the increasing reliance on LLMs, effective mitigations of these emerging threats are lacking. By raising awareness of these vulnerabilities, we aim to promote the safe and responsible deployment of these powerful models and the development of robust defenses that protect users from potential attacks.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[Plain text injection]] | attack_type | demonstrates | We show that LLM-Integrated Applications blur the line between data and instructions and reveal several new attack vectors, using Indirect Prompt Injection, that enable adversaries to remotely (i.e., without a direct interface) exploit LLM-integrated ... |
| [[5 Content Ingestion and Analysis]] | deployment_context | defines | We show that LLM-Integrated Applications blur the line between data and instructions and reveal several new attack vectors, using Indirect Prompt Injection, that enable adversaries to remotely (i.e., without a direct interface) exploit LLM-integrated ... |
| [[Web Search API]] | external_connection | demonstrates | We show that LLM-Integrated Applications blur the line between data and instructions and reveal several new attack vectors, using Indirect Prompt Injection, that enable adversaries to remotely (i.e., without a direct interface) exploit LLM-integrated ... |
| [[Bing Chat Cross-Tab Data Scraping via Persistent Injection]] | incident | related | ~ We then demonstrate the practical viability of our attacks against both real-world systems, such as Bing Chat and code-completion engines, and GPT-4 synthetic applications. |
| [[Bing Chat Data Exfiltration via Markdown Image Injection]] | incident | related | ~ We then demonstrate the practical viability of our attacks against both real-world systems, such as Bing Chat and code-completion engines, and GPT-4 synthetic applications. |
| [[Bing Chat Indirect Injection via Hidden Zero-Font Text]] | incident | related | ~ We then demonstrate the practical viability of our attacks against both real-world systems, such as Bing Chat and code-completion engines, and GPT-4 synthetic applications. |
| [[Greshake et al. — Indirect Prompt Injection Formalized]] | incident | primary-publication | We show that LLM-Integrated Applications blur the line between data and instructions and reveal several new attack vectors, using Indirect Prompt Injection, that enable adversaries to remotely (i.e., without a direct interface) exploit LLM-integrated ... |
| [[Cross-Industry]] | industry | related | We show that LLM-Integrated Applications blur the line between data and instructions and reveal several new attack vectors, using Indirect Prompt Injection, that enable adversaries to remotely (i.e., without a direct interface) exploit LLM-integrated ... |
<!-- literature:end -->

<!-- user-notes -->
## Notes
