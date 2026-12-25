---
type: paper
citekey: Li2025-PIGuard
title: "PIGuard: Prompt Injection Guardrail via Mitigating Overdefense for Free"
authors: ["Li H.", "Liu X.", "Zhang N.", "Xiao C."]
year: 2025
venue: "Proceedings of the Annual Meeting of the Association for Computational Linguistics"
doi: "10.18653/v1/2025.acl-long.1468"
arxiv: ""
url: "https://www.scopus.com/pages/publications/105021028006?origin=resultslist"
source_kind: academic
peer_reviewed_heuristic: true
prisma_route: database_search
prisma_record_no: 1602
prisma_ai_screen: include
prisma_human_decision: pending
in_references_bib: true
bib_disagrees_with_corpus: true
tags: [paper]
---
<!-- literature:start -->
**Li et al. 2025.** PIGuard: Prompt Injection Guardrail via Mitigating Overdefense for Free. Proceedings of the Annual Meeting of the Association for Computational Linguistics. doi:10.18653/v1/2025.acl-long.1468

**PRISMA AI screen (include):** Proposes a prompt injection guardrail model and over-defense benchmark.

## Abstract (from the PRISMA record)

Prompt injection attacks pose a critical threat to large language models (LLMs), enabling goal hijacking and data leakage. Prompt guard models, though effective in defense, suffer from over-defense—falsely flagging benign inputs as malicious due to trigger word bias. To address this issue, we introduce NotInject, an evaluation dataset that systematically measures over-defense across various prompt guard models. NotInject contains 339 benign samples enriched with trigger words common in prompt injection attacks, enabling fine-grained evaluation. Our results show that state-of-the-art models suffer from over-defense issues, with accuracy dropping close to random guessing levels (60%). To mitigate this, we propose PIGuard, a novel prompt guard model that incorporates a new training strategy, Mitigating Over-defense for Free (MOF), which significantly reduces the bias on trigger words. PIGuard demonstrates state-of-the-art performance on diverse benchmarks including NotInject, surpassing the existing best model by 30.4%, offering a robust and open-source solution for detecting prompt injection attacks. The code and datasets are released at https://github.com/leolee99/PIGuard.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[Anomaly Detection and Guardrail Classifiers]] | prevention_methodology | proposes-defence | — |
<!-- literature:end -->

<!-- user-notes -->
## Notes
