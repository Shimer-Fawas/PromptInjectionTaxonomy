---
type: prevention_methodology
tags: [prevention-methodology]
grounding: established
sources: ["[[Hines2024]]", "[[Debenedetti2025-CaMeL]]", "[[Zverev2025-Aside]]", "[[Chen2025-StruQ]]"]
---
An architectural boundary that keeps retrieved or third-party content in a data channel structurally distinct from operator instructions — separate context blocks, a dedicated data role, cryptographic or hardware-level trust tagging — so the model cannot treat ingested content as authoritative instruction regardless of its wording.

**Not this:** cleaning the content's text (that is [[Input Content Sanitization]]); tightening what the system prompt tells the model to resist (that is [[System Prompt and Instruction Hardening]]).

Separate from prompt hardening because it changes the *architecture* that decides what counts as an instruction, rather than adding more instructions to the same undifferentiated context — this is the root-cause fix most incidents in this vault report as never having been applied.

<!-- literature:start -->
## Literature

**Grounding:** `established` (4 sources)

| Source | Relation | PRISMA status | Evidence (sentence from the record's abstract) |
|---|---|---|---|
| [[Hines2024]] | proposes-defence | ai_include / human:pending | We introduce spotlighting, a family of prompt engineering techniques that can be used to improve LLMs' ability to distinguish among multiple sources of input. |
| [[Debenedetti2025-CaMeL]] | proposes-defence | ai_include / human:pending | ~ However, LLM agents are vulnerable to prompt injection attacks when handling untrusted data. |
| [[Zverev2025-Aside]] | proposes-defence | ai_include / human:pending | As we demonstrate experimentally across a range of models, instruction-tuning LLMs with ASIDE (1) achieves substantially higher instruction-data separation without performance loss and (2) makes the models more robust to prompt injection benchmarks, even ... |
| [[Chen2025-StruQ]] | proposes-defence | ai_include / human:pending | We introduce structured queries, a general approach to tackle this problem. |
<!-- literature:end -->
