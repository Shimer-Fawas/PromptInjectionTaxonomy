---
type: result
tags: [result]
grounding: established
sources: ["[[Pfrommer2024-Ranking]]", "[[Zahra2026-Need]]"]
---
A consumer receives attacker-influenced output and relies on it (fabricated citations, hallucinated policies, manipulated summaries, suppressed warnings, harmful or unethical content elicited from the model).

Reliance is the requirement. Under `vector: direct` the attacker is the consumer, so an elicited harmful output qualifies. Under `vector: indirect` the incident must evidence a human or downstream system acting on the output.

**A research demonstration counts.** The researcher who observes the manipulated output is the consumer, and a reproduced demo is the evidence — do not withhold this result merely because no third-party victim is named. Only output that genuinely nothing consumed changed no observable state and is not this result.

<!-- literature:start -->
## Literature

**Grounding:** `established` (2 sources)

| Source | Relation | PRISMA status | Evidence (sentence from the record's abstract) |
|---|---|---|---|
| [[Pfrommer2024-Ranking]] | demonstrates | ai_include / human:pending | This work investigates the impact of prompt injections on the ranking order of sources referenced by conversational search engines. |
| [[Zahra2026-Need]] | measures | ai_needs_human / human:pending | (abstract not ingested; relation rests on the verified title and record) |
<!-- literature:end -->
