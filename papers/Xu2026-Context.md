---
type: paper
citekey: Xu2026-Context
title: "Context Contamination in LLM Analysis of Network Security Logs: Poison with Passive Prompt Injection and Mitigation Evaluation"
authors: ["Lei Xu", "Yang Lu", "Rabimba Karanjai", "Larry Shi", "Hemanth Hegadehalli Madhavarao"]
year: 2026
venue: "USENIX Security Symposium"
doi: "10.48550/arxiv.2607.14493"
arxiv: "2607.14493"
url: "https://www.usenix.org/conference/usenixsecurity26/presentation/karanjai"
source_kind: academic
peer_reviewed_heuristic: true
prisma_route: database_search
prisma_record_no: 344
prisma_ai_screen: include
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Xu et al. 2026.** Context Contamination in LLM Analysis of Network Security Logs: Poison with Passive Prompt Injection and Mitigation Evaluation. USENIX Security Symposium. arXiv:2607.14493. doi:10.48550/arxiv.2607.14493

**PRISMA AI screen (include):** Studies passive prompt injection in network log analysis.

## Abstract (from the PRISMA record)

Large Language Models are increasingly deployed in Security Operations Centers for log analysis tasks including summarization, alert triage, and threat investigation. These systems ingest logs from external-facing services and process network logs as natural language contexts to generate security insights. We demonstrate that this architectural pattern introduces a critical vulnerability: adversaries can embed prompt injection payloads in log-generating fields that persist in storage and are executed when analysts query the LLM, achieving what we term passive prompt injection. We present LogInject, a systematic framework for evaluating these threats. Using LogInject-1.0, a benchmark of 12,847 log entries including 2,569 adversarial samples, we evaluate three production LLMs across four attack objectives: activity concealment, false positive generation, information exfiltration, and output hijacking. Our findings reveal an up to 88.2% attack success rate (83.4% average across models) under the baseline conditions. We introduce Context Stitching, a novel technique that fragments payloads across multiple log entries to evade stateless filters while exploiting LLM long-context reasoning, achieving a 76.4% success rate. As mitigation, we evaluate layered defenses by combining input filtering, prompt hardening, and output validation, demonstrating a 90.4% attack reduction, although 8.4% residual vulnerability persists. Our results establish that LLM-based log analysis creates an inherent confused deputy vulnerability where untrusted data and trusted instructions compete indistinguishably for model attention, requiring defense in-depth architectures and continued human oversight for security-critical decisions.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[Monitoring and Observability System]] | external_connection | demonstrates | We demonstrate that this architectural pattern introduces a critical vulnerability: adversaries can embed prompt injection payloads in log-generating fields that persist in storage and are executed when analysts query the LLM, achieving what we term passive ... |
<!-- literature:end -->

<!-- user-notes -->
## Notes
