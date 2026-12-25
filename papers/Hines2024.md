---
type: paper
citekey: Hines2024
title: "Defending Against Indirect Prompt Injection Attacks With Spotlighting"
authors: ["Hines K.", "Lopez G.", "Hall M.", "Zarfati F.", "Zunger Y.", "Kıcıman E."]
year: 2024
venue: "CEUR Workshop Proceedings"
doi: "10.48550/arxiv.2403.14720"
arxiv: "2403.14720"
url: "https://www.scopus.com/pages/publications/85218410809?origin=resultslist"
source_kind: academic
peer_reviewed_heuristic: true
prisma_route: database_search
prisma_record_no: 1826
prisma_ai_screen: include
prisma_human_decision: pending
in_references_bib: true
tags: [paper]
---
<!-- literature:start -->
**Hines et al. 2024.** Defending Against Indirect Prompt Injection Attacks With Spotlighting. CEUR Workshop Proceedings. arXiv:2403.14720. doi:10.48550/arxiv.2403.14720

**PRISMA AI screen (include):** Proposes spotlighting defence against indirect prompt injection.

## Abstract (from the PRISMA record)

Large Language Models (LLMs), while powerful, are built and trained to process a single text input. In common applications, multiple inputs can be processed by concatenating them together into a single stream of text. However, the LLM is unable to distinguish which sections of prompt belong to various input sources. Indirect prompt injection attacks take advantage of this vulnerability by embedding adversarial instructions into untrusted data being processed alongside user commands. Often, the LLM will mistake the adversarial instructions as user commands to be followed, creating a security vulnerability in the larger system. We introduce spotlighting, a family of prompt engineering techniques that can be used to improve LLMs' ability to distinguish among multiple sources of input. The key insight is to utilize transformations of an input to provide a reliable and continuous signal of its provenance. We evaluate spotlighting as a defense against indirect prompt injection attacks, and find that it is a robust defense that has minimal detrimental impact to underlying NLP tasks. Using GPT-family models, we find that spotlighting reduces the attack success rate from greater than {50}\% to below {2}\% in our experiments with minimal impact on task efficacy.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[Trusted-Untrusted Content Separation]] | prevention_methodology | proposes-defence | We introduce spotlighting, a family of prompt engineering techniques that can be used to improve LLMs' ability to distinguish among multiple sources of input. |
<!-- literature:end -->

<!-- user-notes -->
## Notes
