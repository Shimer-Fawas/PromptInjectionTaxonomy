---
type: paper
citekey: Na2026-Privacy
title: "An Empirical Study of Privacy Leakage Chains via Prompt Injection in Black-Box Chatbot Environments"
authors: ["Hyunsik Na", "Daeseon Choi", "Hongjang Yang"]
year: 2026
venue: "CoRR"
doi: "10.48550/arxiv.2605.18133"
arxiv: "2605.18133"
url: "https://doi.org/10.48550/ARXIV.2605.18133"
source_kind: academic
peer_reviewed_heuristic: false
prisma_route: database_search
prisma_record_no: 159
prisma_ai_screen: include
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Na et al. 2026.** An Empirical Study of Privacy Leakage Chains via Prompt Injection in Black-Box Chatbot Environments. CoRR. arXiv:2605.18133. doi:10.48550/arxiv.2605.18133

**PRISMA AI screen (include):** Empirical study of indirect prompt injection privacy-leakage chains.

## Abstract (from the PRISMA record)

LLM-based chatbot agents increasingly process user requests by combining natural-language reasoning with external tools such as web browsing. These capabilities improve usability, but they also create attack surfaces when untrusted external content is processed as part of a user' s task. This paper studies a privacy-leakage attack chain based on indirect prompt injection in black-box chatbot environments, where the attacker has no access to model weights, system prompts, or agent implementation details including how a trajectory is actually managed during its processing for a query. We first analyze how an attacker can hijack an agent' s intended task by crafting external content that appears benign to the victim while inducing the agent to execute an attacker-defined objective. We then evaluate a new prompt-injection technique, called exemplification, which uses a bridge in the external content to reframe the user prompt and the benign beginning of the retrieved page as few-shot examples before appending the attacker' s objective. We compare its attack success rate with a prior fake-completion technique. Finally, we demonstrate a proof-of-concept data-exfiltration chain using fictitious personal information in a controlled setting. Our results suggest that prompt injection, jailbreak-style instruction steering, and web-tool invocation can be combined into a feasible privacy-leakage path in deployed chatbot agents.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[1 Conversational Assistant]] | deployment_context | demonstrates | This paper studies a privacy-leakage attack chain based on indirect prompt injection in black-box chatbot environments, where the attacker has no access to model weights, system prompts, or agent implementation details including how a trajectory is actually ... |
<!-- literature:end -->

<!-- user-notes -->
## Notes
