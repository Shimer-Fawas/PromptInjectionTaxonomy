---
type: paper
citekey: Pfrommer2024-Ranking
title: "Ranking Manipulation for Conversational Search Engines"
authors: ["Pfrommer S.", "Bai Y.", "Gautam T.", "Sojoudi S."]
year: 2024
venue: "EMNLP 2024 - 2024 Conference on Empirical Methods in Natural Language Processing, Proceedings of the Conference"
doi: "10.18653/v1/2024.emnlp-main.534"
arxiv: "2406.03589"
url: "https://www.scopus.com/pages/publications/85217790584?origin=resultslist"
source_kind: academic
peer_reviewed_heuristic: true
prisma_route: database_search
prisma_record_no: 1895
prisma_ai_screen: include
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Pfrommer et al. 2024.** Ranking Manipulation for Conversational Search Engines. EMNLP 2024 - 2024 Conference on Empirical Methods in Natural Language Processing, Proceedings of the Conference. arXiv:2406.03589. doi:10.18653/v1/2024.emnlp-main.534

**PRISMA AI screen (include):** Studies prompt injection effects on conversational search rankings.

## Abstract (from the PRISMA record)

Major search engine providers are rapidly incorporating Large Language Model (LLM)-generated content in response to user queries. These *conversational search engines* operate by loading retrieved website text into the LLM context for summarization and interpretation. Recent research demonstrates that LLMs are highly vulnerable to jailbreaking and prompt injection attacks, which disrupt the safety and quality goals of LLMs using adversarial strings. This work investigates the impact of prompt injections on the ranking order of sources referenced by conversational search engines. To this end, we introduce a focused dataset of real-world consumer product websites and formalize conversational search ranking as an adversarial problem. Experimentally, we analyze conversational search rankings in the absence of adversarial injections and show that different LLMs vary significantly in prioritizing product name, document content, and context position. We then present a tree-of-attacks-based jailbreaking technique which reliably promotes low-ranked products. Importantly, these attacks transfer effectively to state-of-the-art conversational search engines such as *perplexity.ai*. Given the strong financial incentive for website owners to boost their search ranking, we argue that our problem formulation is of critical importance for future robustness work.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[Web Search API]] | external_connection | demonstrates | This work investigates the impact of prompt injections on the ranking order of sources referenced by conversational search engines. |
| [[ChatGPT Search Hidden Instruction Manipulation]] | incident | related | This work investigates the impact of prompt injections on the ranking order of sources referenced by conversational search engines. |
| [[False output accepted]] | result | demonstrates | This work investigates the impact of prompt injections on the ranking order of sources referenced by conversational search engines. |
<!-- literature:end -->

<!-- user-notes -->
## Notes
