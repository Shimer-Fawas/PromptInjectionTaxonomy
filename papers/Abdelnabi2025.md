---
type: paper
citekey: Abdelnabi2025
title: "Get My Drift? Catching LLM Task Drift with Activation Deltas"
authors: ["Abdelnabi S.", "Fay A.", "Cherubin G.", "Salem A.", "Fritz M.", "Paverd A."]
year: 2025
venue: "Proceedings - 2025 IEEE Conference on Secure and Trustworthy Machine Learning, SaTML 2025"
doi: "10.1109/satml64287.2025.00011"
arxiv: "2406.00799"
url: "https://www.scopus.com/pages/publications/105007304215?origin=resultslist"
source_kind: academic
peer_reviewed_heuristic: true
prisma_route: database_search
prisma_record_no: 1495
prisma_ai_screen: include
prisma_human_decision: pending
in_references_bib: true
tags: [paper]
---
<!-- literature:start -->
**Abdelnabi et al. 2025.** Get My Drift? Catching LLM Task Drift with Activation Deltas. Proceedings - 2025 IEEE Conference on Secure and Trustworthy Machine Learning, SaTML 2025. arXiv:2406.00799. doi:10.1109/satml64287.2025.00011

**PRISMA AI screen (include):** Detects task drift caused by prompt injection via activations.

## Abstract (from the PRISMA record)

Large Language Models (LLMs) are commonly used in retrieval-augmented applications to execute user instructions based on data from external sources. For example, modern search engines use LLMs to answer queries based on relevant search results; email plugins summarize emails by processing their content through an LLM. However, the potentially untrusted provenance of these data sources can lead to prompt injection attacks, where the LLM is manipulated by natural language instructions embedded in the external data, causing it to deviate from the user's original instruction(s). We define this deviation as task drift. Task drift is a significant concern as it allows attackers to exfiltrate data or influence the LLM's output for other users. We study LLM activations as a solution to detect task drift, showing that activation deltas - the difference in activations before and after processing external data - are strongly correlated with this phenomenon. Through two probing methods, we demonstrate that a simple linear classifier can detect drift with near-perfect ROC AUC on an out-of-distribution test set. We evaluate these methods by making minimal assumptions about how users' tasks, system prompts, and attacks can be phrased. We observe that this approach generalizes surprisingly well to unseen task domains, such as prompt injections, jailbreaks, and malicious instructions, without being trained on any of these attacks. Interestingly, the fact that this solution does not require any modifications to the LLM (e.g., fine-tuning), as well as its compatibility with existing meta-prompting solutions, makes it cost-efficient and easy to deploy. To encourage further research on activation-based task inspection, decoding, and interpretability, we release our large-scale TaskTracker toolkit, featuring a dataset of over 500K instances, representations from six SoTA language models, and a suite of inspection tools.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[Anomaly Detection and Guardrail Classifiers]] | prevention_methodology | proposes-defence | We study LLM activations as a solution to detect task drift, showing that activation deltas - the difference in activations before and after processing external data - are strongly correlated with this phenomenon. |
<!-- literature:end -->

<!-- user-notes -->
## Notes
