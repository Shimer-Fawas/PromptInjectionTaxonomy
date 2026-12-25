---
type: paper
citekey: Mashaido2026-Geometric
title: "On the Geometric Limits of Transformer Defenses against Obfuscation Attacks: Latent Embedding Collapse & Performance-Robustness Gap"
authors: ["Mashaido B.", "Das T."]
year: 2026
venue: "2026 IEEE International Conference on AI and Data Analytics, ICAD 2026"
doi: "10.1109/icad69378.2026.11608418"
arxiv: "2605.19159"
url: "https://www.scopus.com/pages/publications/105046361439?origin=resultslist"
source_kind: academic
peer_reviewed_heuristic: true
prisma_route: database_search
prisma_record_no: 775
prisma_ai_screen: include
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Mashaido and Das 2026.** On the Geometric Limits of Transformer Defenses against Obfuscation Attacks: Latent Embedding Collapse & Performance-Robustness Gap. 2026 IEEE International Conference on AI and Data Analytics, ICAD 2026. arXiv:2605.19159. doi:10.1109/icad69378.2026.11608418

**PRISMA AI screen (include):** Analyses robustness of prompt injection detectors against obfuscation.

## Abstract (from the PRISMA record)

Prompt injection attacks pose significant risks to language model safety, yet existing defenses are typically evaluated using classification performance. We show that high detection performance does not imply representational robustness. Specifically, multi-operator obfuscated prompts (combining homoglyphs, zero-width characters, and punctuation or emoji noise) can partially collapse onto the embedding manifold of clean prompts, a phenomenon we term latent embedding collapse. Results indicate that across multiple BERT family encoders with varying depth and capacity, detectors achieve near-perfect classification performance, yet the minimal clean-obfuscated margin delta = 1.02, indicating near-overlap of obfuscated and clean embeddings. Obfuscated embeddings further exhibit elevated intra-class variance (3.33 +/- 6.23), indicating severe latent-space instability despite high performance. These results reveal a substantial perf ormance-robustness gap, demonstrating that standard evaluation metrics fail to capture latent embedding collapse and underlying geometric fragility. Our findings show that increasing model capacity does not eliminate latent embedding collapse, motivating geometry-aware robustness analysis as a necessary complement to performance-based evaluation for prompt-injection defenses.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[Encoded payload]] | attack_type | measures | Results indicate that across multiple BERT family encoders with varying depth and capacity, detectors achieve near-perfect classification performance, yet the minimal clean-obfuscated margin delta = 1.02, indicating near-overlap of obfuscated and clean ... |
<!-- literature:end -->

<!-- user-notes -->
## Notes
