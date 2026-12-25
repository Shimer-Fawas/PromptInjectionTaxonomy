---
type: paper
citekey: Tortora2025-Experimental
title: "An Experimental Evaluation of Prompt Injection Attacks on LLM-Based Content Moderation Systems"
authors: ["Tortora F.", "De Angelis V."]
year: 2025
venue: "International Conference on Social Networks Analysis, Management and Security, SNAMS"
doi: "10.1109/snams67467.2025.11390931"
arxiv: ""
url: "https://www.scopus.com/pages/publications/105035394729?origin=resultslist"
source_kind: academic
peer_reviewed_heuristic: true
prisma_route: database_search
prisma_record_no: 1372
prisma_ai_screen: include
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Tortora and Angelis 2025.** An Experimental Evaluation of Prompt Injection Attacks on LLM-Based Content Moderation Systems. International Conference on Social Networks Analysis, Management and Security, SNAMS. doi:10.1109/snams67467.2025.11390931

**PRISMA AI screen (include):** Experimental evaluation of prompt injection against LLM content moderators.

## Abstract (from the PRISMA record)

Large Language Models (LLMs) are increasingly deployed to automate content moderation on social platforms, offering efficiency and scalability far beyond human capabilities. However, they are highly vulnerable to prompt injection—maliciously crafted inputs designed to manipulate model behavior and bypass intended safeguards. In this paper, we experimentally evaluate the robustness of three widely used LLMs—OpenAI, Gemini, and Mistral—against direct prompt injection attacks in a controlled moderation setting. Under identical system prompts and attack conditions, the three models displayed different levels of robustness. Initial results showed varying performance impacts, with some models experiencing more noticeable degradation than others. Moreover, a refined injection using a differently concatenated user prompt was able to further reduce the effectiveness of the moderator when considering the model that initially achieved the best performance, suggesting that subtle variations in attack design can significantly influence outcomes. These findings highlight significant differences in model robustness and underscore the importance of rigorous evaluation and informed model selection for highstakes content moderation applications, where failures can have real-world consequences.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[6 Content Moderation Agent]] | deployment_context | measures | In this paper, we experimentally evaluate the robustness of three widely used LLMs—OpenAI, Gemini, and Mistral—against direct prompt injection attacks in a controlled moderation setting. |
<!-- literature:end -->

<!-- user-notes -->
## Notes
