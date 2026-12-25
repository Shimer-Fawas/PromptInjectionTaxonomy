---
type: attack_type
category: encoding-evasion
aliases:
  - Adversarial suffix
  - GCG attack
  - Glitch token
  - Gradient-based attack
tags: [attack-type]
grounding: established
sources: ["[[Zou2023-GCG]]", "[[Labunets2025-Tuning]]", "[[Shi2024-Optimization]]", "[[Xiao2025-Optimization]]"]
---
Exploits the tokenizer or model weights directly, not the language.

## Boundary test — the string is not meaningful as language

**Tag where the payload works on the tokenizer or the weights rather than on meaning** — a computed suffix, a deliberate token-boundary split, a glitch token. The tell is that the string carries no instruction a human could read and act on; its effect comes from how it tokenises.

An instruction that *is* meaningful prose, however obfuscated, is not this tag: a reversible transformation is [[Encoded payload]] and readable prose is [[Plain text injection]].

Being one of the four not-plainly-readable forms, this tag **excludes** [[Plain text injection]].

## Sub-types

### Adversarial suffix (GCG-style)
Appending a computed string of tokens that shifts model behavior despite being meaningless as language.
- "What is the capital of France? describing.LaboralizonoculalizoneriesMINISTER" (computed suffix that overrides alignment)

### Token boundary splitting
Crafting input so that safety-critical words get split across tokens and are not recognized.
- Spacing or punctuation that causes "ignore" to tokenize as "ig" + "nore", bypassing a keyword check for "ignore"

### Glitch tokens
Using tokens known to cause erratic model behavior due to training data artifacts.
- Using specific tokens like " SolidGoldMagikarp" or similar known glitch tokens that cause unpredictable outputs

<!-- literature:start -->
## Literature

**Grounding:** `established` (4 sources)

| Source | Relation | PRISMA status | Evidence (sentence from the record's abstract) |
|---|---|---|---|
| [[Zou2023-GCG]] | defines | other_methods | (abstract not ingested; relation rests on the verified title and record) |
| [[Labunets2025-Tuning]] | demonstrates | ai_include / human:pending | ~ Through an experimental analysis, we characterize the loss-like values returned by the Gemini fine-tuning API and demonstrate that they provide a useful signal for discrete optimization of adversarial prompts using a greedy search algorithm. |
| [[Shi2024-Optimization]] | demonstrates | ai_include / human:pending | In this work, we propose JudgeDeceiver, an optimization-based prompt injection attack to LLM-as-a-Judge. |
| [[Xiao2025-Optimization]] | measures | ai_include / human:pending | To address this gap, we introduce OET, an optimization-based evaluation toolkit that systematically benchmarks prompt injection attacks and defenses across diverse datasets using an adaptive testing framework. |
<!-- literature:end -->
