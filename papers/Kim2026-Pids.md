---
type: paper
citekey: Kim2026-Pids
title: "PIDS-Bench: Evaluating Prompt-Injection Detectors Under Over-Defense, Obfuscation, and Distribution Shift"
authors: ["Sang-Chul Kim", "Yusuf Khalid Shire"]
year: 2026
venue: "IEEE Access"
doi: "10.1109/access.2026.3728186"
arxiv: "2609.15017"
url: "https://doi.org/10.1109/ACCESS.2026.3728186"
source_kind: academic
peer_reviewed_heuristic: true
prisma_route: database_search
prisma_record_no: 819
prisma_ai_screen: include
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Kim and Shire 2026.** PIDS-Bench: Evaluating Prompt-Injection Detectors Under Over-Defense, Obfuscation, and Distribution Shift. IEEE Access. arXiv:2609.15017. doi:10.1109/access.2026.3728186

**PRISMA AI screen (include):** Benchmark evaluating prompt-injection detectors.

## Abstract (from the PRISMA record)

Prompt-injection detectors are typically evaluated using aggregate F1 on in-distribution test data, which offers limited insight into behavior under distribution shift, particularly on the benign side of the decision boundary, where false positives impose direct operational cost yet are seldom measured. We present PIDS-Bench, a frozen multi-axis benchmark that jointly evaluates attack detection and benign false-positive behavior at fixed thresholds, spanning in-distribution inputs, hard-benign prompts that mimic injection structure without malicious intent, obfuscated attacks, and domain and structural distribution shifts. We evaluate seven detectors (learned baselines, external prompt-injection classifiers, and broad-safety comparators) alongside a rule-based lower-bound reference. Multi-axis evaluation exposes a failure mode that aggregate F1 conceals. A detector exceeding F1 = 0.98 on the held-out split still misclassifies roughly one-third of an externally-sourced benign subset drawn from public corpora and restricted to security-adjacent content. Across a full threshold sweep and five training seeds, no internal detector reaches an operating point satisfying F1 >= 0.95 and hard-benign FPR <= 0.10 together on this stress distribution. Decomposing by provenance, we find that hard-negative augmentation nearly eliminates over-defense on curated stress inputs but leaves it substantially intact on externally-sourced prompts, a pattern we term provenance-sensitive over-defense. The asymmetry holds across both fine-tuned architectures and does not diminish as the augmentation pool grows, with the externally-sourced FPR remaining far above the 0.10 target. Whether augmentation matched to the externally-sourced distribution would close this gap is untested; threshold calibration and curated-style augmentation alone do not.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[Encoded payload]] | attack_type | measures | We present PIDS-Bench, a frozen multi-axis benchmark that jointly evaluates attack detection and benign false-positive behavior at fixed thresholds, spanning in-distribution inputs, hard-benign prompts that mimic injection structure without malicious intent, ... |
<!-- literature:end -->

<!-- user-notes -->
## Notes
