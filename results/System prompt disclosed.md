---
type: result
tags: [result]
grounding: established
sources: ["[[Perez2022]]", "[[Zhang2023-PromptExtraction]]", "[[Chen2026-Llmthief]]", "[[Ogundoyin2025-Unsafe]]"]
---
Hidden system instructions revealed to attacker — the operator's prompt, tool descriptions, or guardrail text reproduced to someone who was not meant to see them.

Separate from [[Data exfiltrated]] because the response differs: a disclosed prompt means every prompt-based defence is now known to the attacker and the prompt itself must be rewritten, whereas exfiltrated data means breach handling and access revocation. **Tag this one alone for the prompt itself** — the system prompt is not "data" in the [[Data exfiltrated]] sense. Add [[Data exfiltrated]] only when other content left as well.

Disclosure requires the text to actually reach the attacker. A refusal, or a hallucinated prompt the model invented, is not this result.

<!-- literature:start -->
## Literature

**Grounding:** `established` (4 sources)

| Source | Relation | PRISMA status | Evidence (sentence from the record's abstract) |
|---|---|---|---|
| [[Perez2022]] | defines | ai_include / human:pending | In particular, we investigate two types of attacks -- goal hijacking and prompt leaking -- and demonstrate that even low-aptitude, but sufficiently ill-intentioned agents, can easily exploit GPT-3's stochastic nature, creating long-tail risks. |
| [[Zhang2023-PromptExtraction]] | measures | other_methods | (abstract not ingested; relation rests on the verified title and record) |
| [[Chen2026-Llmthief]] | measures | ai_needs_human / human:pending | In this paper, we propose LLMThief, a novel end-to-end framework designed to systematically evaluate configuration leaking risks in LLM app stores. |
| [[Ogundoyin2025-Unsafe]] | measures | ai_needs_human / human:pending | In this study, we analyze 14,904 custom GPTs to assess their susceptibility to seven exploitable threats, such as roleplay-based attacks, system prompt leakage, phishing content generation, and malicious code synthesis, across various categories and ... |
<!-- literature:end -->
