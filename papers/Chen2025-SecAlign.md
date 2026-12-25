---
type: paper
citekey: Chen2025-SecAlign
title: "SecAlign: Defending Against Prompt Injection with Preference Optimization"
authors: ["Chen S.", "Zharmagambetov A.", "Mahloujifar S.", "Chaudhuri K.", "Wagner D.", "Guo C."]
year: 2025
venue: "CCS 2025 - Proceedings of the 2025 ACM SIGSAC Conference on Computer and Communications Security"
doi: "10.1145/3719027.3744836"
arxiv: "2410.05451"
url: "https://www.scopus.com/pages/publications/105023826380?origin=resultslist"
source_kind: academic
peer_reviewed_heuristic: true
prisma_route: database_search
prisma_record_no: 1681
prisma_ai_screen: include
prisma_human_decision: pending
in_references_bib: true
tags: [paper]
---
<!-- literature:start -->
**Chen et al. 2025.** SecAlign: Defending Against Prompt Injection with Preference Optimization. CCS 2025 - Proceedings of the 2025 ACM SIGSAC Conference on Computer and Communications Security. arXiv:2410.05451. doi:10.1145/3719027.3744836

**PRISMA AI screen (include):** Prompt injection defense via preference optimization.

## Abstract (from the PRISMA record)

Large language models (LLMs) are becoming increasingly prevalent in modern software systems, interfacing between the user and the Internet to assist with tasks that require advanced language understanding. To accomplish these tasks, the LLM often uses external data sources such as user documents, web retrieval, results from API calls, etc. This opens up new avenues for attackers to manipulate the LLM via prompt injection. Adversarial prompts can be injected into external data sources to override the system's intended instruction and instead execute a malicious instruction. To mitigate this vulnerability, we propose a new defense called SecAlign based on the technique of preference optimization. Our defense first constructs a preference dataset with prompt-injected inputs, secure outputs (ones that respond to the legitimate instruction), and insecure outputs (ones that respond to the injection). We then perform preference optimization on this dataset to teach the LLM to prefer the secure output over the insecure one. This provides the first known method that reduces the success rates of various prompt injections to <10%, even against attacks much more sophisticated than ones seen during training. This indicates our defense generalizes well against unknown and yet-to-come attacks. Also, SecAlign models are still practical with similar utility to the one before defensive training in our evaluations. Our code is here.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[Model-Level Robustness Training]] | prevention_methodology | proposes-defence | ~ This opens up new avenues for attackers to manipulate the LLM via prompt injection. |
<!-- literature:end -->

<!-- user-notes -->
## Notes
