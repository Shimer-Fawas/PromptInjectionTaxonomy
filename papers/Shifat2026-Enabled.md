---
type: paper
citekey: Shifat2026-Enabled
title: "LLM-Enabled Open-Source Systems in the Wild: An Empirical Study of Vulnerabilities in GitHub Security Advisories"
authors: ["Shifat F.T.", "Baburaj H.", "Zhou C.", "Sarker J.", "Imran M.M."]
year: 2026
venue: "FSE Companion 2026 - Proceedings of the 34th ACM International Conference on the Foundations of Software Engineering"
doi: "10.1145/3803437.3805532"
arxiv: "2604.04288"
url: "https://www.scopus.com/pages/publications/105045839480?origin=resultslist"
source_kind: academic
peer_reviewed_heuristic: true
prisma_route: database_search
prisma_record_no: 682
prisma_ai_screen: ""
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Shifat et al. 2026.** LLM-Enabled Open-Source Systems in the Wild: An Empirical Study of Vulnerabilities in GitHub Security Advisories. FSE Companion 2026 - Proceedings of the 34th ACM International Conference on the Foundations of Software Engineering. arXiv:2604.04288. doi:10.1145/3803437.3805532

## Abstract (from the PRISMA record)

Large language models (LLMs) are increasingly embedded in open-source software (OSS) ecosystems, creating complex interactions among natural language prompts, probabilistic model outputs, and execution-capable components. However, it remains unclear whether traditional vulnerability disclosure frameworks adequately capture these model-mediated risks. To investigate this, we analyze 295 GitHub Security Advisories published between January 2025 and January 2026 that reference LLM-related components, and we manually annotate a sample of 100 advisories using the OWASP Top 10 for LLM Applications 2025. We find no evidence of new implementation-level weakness classes specific to LLM systems. Most advisories map to established CWEs, particularly injection and deserialization weaknesses. At the same time, the OWASP-based analysis reveals recurring architectural risk patterns, especially Supply Chain, Excessive Agency, and Prompt Injection, which often co-occur across multiple stages of execution. These results suggest that existing advisory metadata captures code-level defects but underrepresents model-mediated exposure. We conclude that combining the CWE and OWASP perspectives provides a more complete and necessary view of vulnerabilities in LLM-integrated systems.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[Vendor Vulnerability Patch]] | prevention_methodology | related | To investigate this, we analyze 295 GitHub Security Advisories published between January 2025 and January 2026 that reference LLM-related components, and we manually annotate a sample of 100 advisories using the OWASP Top 10 for LLM Applications 2025. |
<!-- literature:end -->

<!-- user-notes -->
## Notes
