---
type: paper
citekey: Chauhan2026-Caught
title: "Caught in the Act(ivation): Toward Pre-Output and Multi-Turn Detection of Credential Exfiltration by LLM Agents"
authors: ["Kargi Chauhan", "Pratibha Revankar"]
year: 2026
venue: "arXiv"
doi: "10.48550/arxiv.2606.04141"
arxiv: "2606.04141"
url: "http://arxiv.org/abs/2606.04141v1"
source_kind: academic
peer_reviewed_heuristic: false
prisma_route: database_search
prisma_record_no: 295
prisma_ai_screen: needs_human
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Chauhan and Revankar 2026.** Caught in the Act(ivation): Toward Pre-Output and Multi-Turn Detection of Credential Exfiltration by LLM Agents. arXiv. arXiv:2606.04141. doi:10.48550/arxiv.2606.04141

**PRISMA AI screen (needs_human):** Defenses against credential exfiltration induced by indirect prompt injection.

## Abstract (from the PRISMA record)

LLM agents often place sensitive credentials in the same context window as untrusted retrieved content, creating a direct path for indirect prompt injection to induce credential exfiltration. We study this failure mode through three complementary defenses. First, we ask whether activation probes can detect credential access before output tokens are emitted. Second, we construct honeytokens from format-specific character models and calibrate detection with split conformal prediction. Third, we treat multi-turn exfiltration as a cumulative information-flow problem and track an estimated leakage budget across conversation turns. In controlled experiments on open-weight models, activation features separate benign and credential-seeking prompts with high accuracy, including under held-out encoding transformations. In a small synthetic multi-turn suite, cumulative accounting detects attacks that per-turn detectors miss. These results are preliminary: the multi-turn benchmark is in-house and small, the activation method requires white-box access, and the information estimator provides a practical signal rather than a formal upper bound. Still, the results suggest that credential-exfiltration defenses should combine pre-output monitoring, calibrated canary detection, and temporal leakage accounting rather than relying only on text-level output filters.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[Credentials stolen]] | result | measures | ~ LLM agents often place sensitive credentials in the same context window as untrusted retrieved content, creating a direct path for indirect prompt injection to induce credential exfiltration. |
<!-- literature:end -->

<!-- user-notes -->
## Notes
