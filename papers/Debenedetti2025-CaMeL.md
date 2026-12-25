---
type: paper
citekey: Debenedetti2025-CaMeL
title: "Defeating Prompt Injections by Design"
authors: ["Debenedetti E.", "Shumailov I.", "Fan T.", "Hayes J.", "Carlini N.", "Fabian D.", "Kern C.", "Shi C.", "Terzis A.", "Tramer F."]
year: 2026
venue: "Proceedings - 2026 IEEE Conference on Secure and Trustworthy Machine Learning, SaTML 2026"
doi: "10.1109/satml68715.2026.00040"
arxiv: "2503.18813"
url: "https://www.scopus.com/pages/publications/105053330769?origin=resultslist"
source_kind: academic
peer_reviewed_heuristic: true
prisma_route: database_search
prisma_record_no: 382
prisma_ai_screen: include
prisma_human_decision: pending
in_references_bib: true
tags: [paper]
---
<!-- literature:start -->
**Debenedetti et al. 2026.** Defeating Prompt Injections by Design. Proceedings - 2026 IEEE Conference on Secure and Trustworthy Machine Learning, SaTML 2026. arXiv:2503.18813. doi:10.1109/satml68715.2026.00040

**PRISMA AI screen (include):** Proposes CaMeL, a design-level defense against prompt injection in LLM agents.

## Abstract (from the PRISMA record)

Large Language Models (LLMs) are increasingly deployed in agentic systems that interact with an untrusted environment. However, LLM agents are vulnerable to prompt injection attacks when handling untrusted data. In this paper we propose CaMeL, a robust defense that creates a protective system layer around the LLM, securing it even when underlying models are susceptible to attacks. To operate, CaMeL explicitly extracts the control and data flows from the (trusted) query; therefore, the untrusted data retrieved by the LLM can never impact the program flow. To further improve security, CaMeL uses a notion of a capability to prevent the exfiltration of private data over unauthorized data flows by enforcing security policies when tools are called. We demonstrate effectiveness of CaMeL by solving $77\%$ of tasks with provable security (compared to $84\%$ with an undefended system) in AgentDojo. We release CaMeL at https://github.com/google-research/camel-prompt-injection.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[Information-Flow Control and Policy Enforcement]] | prevention_methodology | proposes-defence | ~ However, LLM agents are vulnerable to prompt injection attacks when handling untrusted data. |
| [[Trusted-Untrusted Content Separation]] | prevention_methodology | proposes-defence | ~ However, LLM agents are vulnerable to prompt injection attacks when handling untrusted data. |
<!-- literature:end -->

<!-- user-notes -->
## Notes
