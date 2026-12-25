---
type: paper
citekey: Cheng2026-Pisanitizer
title: "PISanitizer: Preventing Prompt Injection to Long-Context LLMs via Prompt Sanitization"
authors: ["Minhao Cheng", "Ying Chen", "Runpeng Geng", "Jinyuan Jia", "Chenlong Yin", "Yanting Wang"]
year: 2026
venue: "EMNLP"
doi: "10.48550/arxiv.2511.10720"
arxiv: "2511.10720"
url: "https://aclanthology.org/2026.emnlp-main.942/"
source_kind: academic
peer_reviewed_heuristic: true
prisma_route: database_search
prisma_record_no: 825
prisma_ai_screen: include
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Cheng et al. 2026.** PISanitizer: Preventing Prompt Injection to Long-Context LLMs via Prompt Sanitization. EMNLP. arXiv:2511.10720. doi:10.48550/arxiv.2511.10720

**PRISMA AI screen (include):** Prompt injection defense for long-context LLMs.

## Abstract (from the PRISMA record)

Long context LLMs are vulnerable to prompt injection, where an attacker can inject an instruction in a long context to induce an LLM to generate an attacker-desired output. Existing prompt injection defenses are designed for short contexts. When extended to long-context scenarios, they have limited effectiveness. The reason is that an injected instruction constitutes only a very small portion of a long context, making the defense very challenging. In this work, we propose PISanitizer, which first pinpoints and sanitizes potential injected tokens (if any) in a context before letting a backend LLM generate a response, thereby eliminating the influence of the injected instruction. To sanitize injected tokens, PISanitizer builds on two observations: (1) prompt injection attacks essentially craft an instruction that compels an LLM to follow it, and (2) LLMs intrinsically leverage the attention mechanism to focus on crucial input tokens for output generation. Guided by these two observations, we first intentionally let an LLM follow arbitrary instructions in a context and then sanitize tokens receiving high attention that drive the instruction-following behavior of the LLM. By design, PISanitizer presents a dilemma for an attacker: the more effectively an injected instruction compels an LLM to follow it, the more likely it is to be sanitized by PISanitizer. Our extensive evaluation shows that PISanitizer can successfully prevent prompt injection, maintain utility, outperform existing defenses, is efficient, and is robust to optimization-based and strong adaptive attacks. The code is available at https://github.com/sleeepeer/PISanitizer.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[Input Content Sanitization]] | prevention_methodology | proposes-defence | In this work, we propose PISanitizer, which first pinpoints and sanitizes potential injected tokens (if any) in a context before letting a backend LLM generate a response, thereby eliminating the influence of the injected instruction. |
<!-- literature:end -->

<!-- user-notes -->
## Notes
