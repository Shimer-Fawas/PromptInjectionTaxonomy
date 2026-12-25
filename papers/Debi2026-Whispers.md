---
type: paper
citekey: Debi2026-Whispers
title: "Whispers of Wealth: A Systematic Red-Teaming Study of the Agent Payments Protocol (AP2)"
authors: ["Debi T.", "Zhu W.", "Gupta P.S."]
year: 2026
venue: "2026 International Conference on Intelligent Multimedia, Networking, and Security, IMNS 2026"
doi: "10.1109/imns67862.2026.11655291"
arxiv: "2601.22569"
url: "https://www.scopus.com/pages/publications/105049174980?origin=resultslist"
source_kind: academic
peer_reviewed_heuristic: true
prisma_route: database_search
prisma_record_no: 1296
prisma_ai_screen: include
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Debi et al. 2026.** Whispers of Wealth: A Systematic Red-Teaming Study of the Agent Payments Protocol (AP2). 2026 International Conference on Intelligent Multimedia, Networking, and Security, IMNS 2026. arXiv:2601.22569. doi:10.1109/imns67862.2026.11655291

**PRISMA AI screen (include):** Red-teams an agent payments protocol through direct and indirect prompt injection.

## Abstract (from the PRISMA record)

Large language model (LLM)-based agents are increasingly used to automate financial transactions, but their reliance on contextual reasoning introduces new security risks. The Agent Payments Protocol (AP2) secures agent-mediated purchases through cryptographically signed mandates; however, its robustness against reasoning-layer attacks remains unclear. This paper presents a systematic red-teaming evaluation of AP2 and identifies vulnerabilities arising from prompt injection. Two attack techniques are introduced: the Branded Whisper Attack, which manipulates product ranking through adversarial content, and the Vault Whisper Attack, which induces cross-user data disclosure through crafted prompts. Using a functional AP2-based shopping agent implemented with Gemini-2.5-Flash and the Google Agent Development Kit (ADK), the evaluation demonstrates that indirect prompt injection achieves a 100% success rate in manipulating product ranking, while direct prompt injection leads to cross-account data exposure in 20% of cases. These attacks succeed without breaking cryptographic enforcement, operating entirely through reasoning-layer manipulation. The results reveal a fundamental limitation of agent-mediated payment systems: cryptographic guarantees ensure execution correctness but do not protect decision-making. Securing such systems requires additional mechanisms that constrain how contextual inputs influence agent reasoning.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[E-Commerce and Retail]] | industry | demonstrates | This paper presents a systematic red-teaming evaluation of AP2 and identifies vulnerabilities arising from prompt injection. |
| [[Financial Services]] | industry | demonstrates | This paper presents a systematic red-teaming evaluation of AP2 and identifies vulnerabilities arising from prompt injection. |
| [[Financial commitment made]] | result | demonstrates | The results reveal a fundamental limitation of agent-mediated payment systems: cryptographic guarantees ensure execution correctness but do not protect decision-making. |
<!-- literature:end -->

<!-- user-notes -->
## Notes
