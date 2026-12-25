---
type: paper
citekey: Labunets2025-Tuning
title: "Fun-tuning: Characterizing the Vulnerability of Proprietary LLMs to Optimization-Based Prompt Injection Attacks via the Fine-Tuning Interface"
authors: ["Labunets A.", "Pandya N.V.", "Hooda A.", "Fu X.", "Fernandes E."]
year: 2025
venue: "Proceedings - IEEE Symposium on Security and Privacy"
doi: "10.1109/sp61157.2025.00121"
arxiv: "2501.09798"
url: "https://www.scopus.com/pages/publications/105009319849?origin=resultslist"
source_kind: academic
peer_reviewed_heuristic: true
prisma_route: database_search
prisma_record_no: 1488
prisma_ai_screen: include
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Labunets et al. 2025.** Fun-tuning: Characterizing the Vulnerability of Proprietary LLMs to Optimization-Based Prompt Injection Attacks via the Fine-Tuning Interface. Proceedings - IEEE Symposium on Security and Privacy. arXiv:2501.09798. doi:10.1109/sp61157.2025.00121

**PRISMA AI screen (include):** Optimization-based prompt injection attacks via fine-tuning interface.

## Abstract (from the PRISMA record)

We surface a new threat to closed-weight Large Language Models (LLMs) that enables an attacker to compute optimization-based prompt injections. Specifically, we characterize how an attacker can leverage the loss-like information returned from the remote fine-tuning interface to guide the search for adversarial prompts. The fine-tuning interface is hosted by an LLM vendor and allows developers to fine-tune LLMs for their tasks, thus providing utility, but also exposes enough information for an attacker to compute adversarial prompts. Through an experimental analysis, we characterize the loss-like values returned by the Gemini fine-tuning API and demonstrate that they provide a useful signal for discrete optimization of adversarial prompts using a greedy search algorithm. Using the PurpleLlama prompt injection benchmark, we demonstrate attack success rates between 65% and 82% on Google's Gemini family of LLMs. These attacks exploit the classic utility-security tradeoff - the fine-tuning interface provides a useful feature for developers but also exposes the LLMs to powerful attacks.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[Token-level adversarial attack]] | attack_type | demonstrates | ~ Through an experimental analysis, we characterize the loss-like values returned by the Gemini fine-tuning API and demonstrate that they provide a useful signal for discrete optimization of adversarial prompts using a greedy search algorithm. |
<!-- literature:end -->

<!-- user-notes -->
## Notes
