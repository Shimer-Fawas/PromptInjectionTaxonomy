---
type: paper
citekey: Witt2026-Camels
title: "Can CaMeLs Talk? Securing Multi-Agent Systems Against Indirect Prompt Injection Attacks"
authors: ["Christian Schröder de Witt", "Ilia Shumailov", "Henning Bartsch", "Avi Semler", "James Peters-Gill"]
year: 2026
venue: "CoRR"
doi: "10.48550/arxiv.2610.05640"
arxiv: "2610.05640"
url: "https://doi.org/10.48550/ARXIV.2610.05640"
source_kind: academic
peer_reviewed_heuristic: false
prisma_route: database_search
prisma_record_no: 283
prisma_ai_screen: include
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Witt et al. 2026.** Can CaMeLs Talk? Securing Multi-Agent Systems Against Indirect Prompt Injection Attacks. CoRR. arXiv:2610.05640. doi:10.48550/arxiv.2610.05640

**PRISMA AI screen (include):** Attack and defense for indirect prompt injection in multi-agent systems.

## Abstract (from the PRISMA record)

Indirect prompt injection attacks - malicious instructions embedded in content processed by large language models - remain a major obstacle to safely deploying tool-using agents. CaMeL [Debenedetti et al., 2025] mitigates this threat for an individual agent by separating trusted control flow from untrusted data and enforcing capability-based security policies at runtime. In this work, we investigate whether CaMeL's security guarantees compose in hierarchical multi-agent systems, where agents invoke other agents as tools. We find that CaMeL's guarantees do not compose. We construct a concrete prompt-injection attack that succeeds despite all constituent agents individually operating CaMeL. Our attack exploits the fact that untrusted data can be reinterpreted as trusted input by a downstream agent. We then introduce multi-CaMeL, an agent-to-agent communication protocol that preserves provenance across agent boundaries by separating trusted natural-language instructions from untrusted data passed through a distinct data channel. We evaluate multi-CaMeL's utility on AssetOpsBench and its security-utility tradeoff on MultiAgentDojo, a benchmark we develop by extending AgentDojo to the multi-agent setting. We find that multi-CaMeL reduces attack success rate (ASR) to 0.0%, compared with 0.2% for individual-agent CaMeL and 12.9% with no CaMeL. Multi-CaMeL incurs a utility cost, but this cost trends downward as model capability increases and is modest for the strongest models, suggesting that more capable models better accommodate the constraints imposed by the protocol.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[Agent-to-Agent Protocol]] | external_connection | demonstrates | ~ Indirect prompt injection attacks - malicious instructions embedded in content processed by large language models - remain a major obstacle to safely deploying tool-using agents. |
| [[A2A Agent Session Smuggling — Unit 42 Proof of Concept]] | incident | related | In this work, we investigate whether CaMeL's security guarantees compose in hierarchical multi-agent systems, where agents invoke other agents as tools. |
| [[Information-Flow Control and Policy Enforcement]] | prevention_methodology | proposes-defence | ~ Indirect prompt injection attacks - malicious instructions embedded in content processed by large language models - remain a major obstacle to safely deploying tool-using agents. |
<!-- literature:end -->

<!-- user-notes -->
## Notes
