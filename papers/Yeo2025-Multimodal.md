---
type: paper
citekey: Yeo2025-Multimodal
title: "Multimodal Prompt Injection Attacks: Risks and Defenses for Modern LLMs"
authors: ["Andrew Yeo", "Daeseon Choi"]
year: 2025
venue: "CoRR"
doi: "10.48550/arxiv.2509.05883"
arxiv: "2509.05883"
url: "https://doi.org/10.48550/ARXIV.2509.05883"
source_kind: academic
peer_reviewed_heuristic: false
prisma_route: database_search
prisma_record_no: 1589
prisma_ai_screen: include
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Yeo and Choi 2025.** Multimodal Prompt Injection Attacks: Risks and Defenses for Modern LLMs. CoRR. arXiv:2509.05883. doi:10.48550/arxiv.2509.05883

**PRISMA AI screen (include):** Experimental evaluation of multimodal prompt injection on commercial models.

## Abstract (from the PRISMA record)

Large Language Models (LLMs) have seen rapid adoption in recent years, with industries increasingly relying on them to maintain a competitive advantage. These models excel at interpreting user instructions and generating human-like responses, leading to their integration across diverse domains, including consulting and information retrieval. However, their widespread deployment also introduces substantial security risks, most notably in the form of prompt injection and jailbreak attacks. To systematically evaluate LLM vulnerabilities -- particularly to external prompt injection -- we conducted a series of experiments on eight commercial models. Each model was tested without supplementary sanitization, relying solely on its built-in safeguards. The results exposed exploitable weaknesses and emphasized the need for stronger security measures. Four categories of attacks were examined: direct injection, indirect (external) injection, image-based injection, and prompt leakage. Comparative analysis indicated that Claude 3 demonstrated relatively greater robustness; nevertheless, empirical findings confirm that additional defenses, such as input normalization, remain necessary to achieve reliable protection.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[ChatGPT Image Prompt Injection Conversation Exfiltration]] | incident | related | ~ Four categories of attacks were examined: direct injection, indirect (external) injection, image-based injection, and prompt leakage. |
| [[Google Bard Image-to-Prompt Injection]] | incident | related | ~ Four categories of attacks were examined: direct injection, indirect (external) injection, image-based injection, and prompt leakage. |
<!-- literature:end -->

<!-- user-notes -->
## Notes
