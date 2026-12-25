---
type: prevention_methodology
tags: [prevention-methodology]
grounding: established
sources: ["[[Chen2025-StruQ]]", "[[Chen2025-SecAlign]]", "[[Guo2025-Meta]]", "[[Chang2026-Secpo]]", "[[Li2026-Self]]", "[[Gungor2026-Copa]]", "[[Wallace2024]]", "[[Chen2025-Early]]"]
---
Changing the model's weights so that it ignores instructions arriving in the data channel: supervised fine-tuning on injected inputs paired with the secure response (StruQ), preference optimisation that rewards the secure output over the injected one (SecAlign, Meta SecAlign), adversarial or continual training against adaptive attacks, and instruction-hierarchy training. The defence lives in the model, so it travels with the weights and needs no change to the application.

**Not this:** wording in the prompt (that is [[System Prompt and Instruction Hardening]]); a separate classifier in front of the model (that is [[Anomaly Detection and Guardrail Classifiers]]); an interface that keeps data and instructions in different channels at run time (that is [[Trusted-Untrusted Content Separation]]). Training makes the model prefer the right channel. An architecture removes the choice.

<!-- literature:start -->
## Literature

**Grounding:** `established` (8 sources)

| Source | Relation | PRISMA status | Evidence (sentence from the record's abstract) |
|---|---|---|---|
| [[Chen2025-StruQ]] | proposes-defence | ai_include / human:pending | ~ Prompt injection attacks are an important threat: they trick the model into deviating from the original application's instructions and instead follow user directives. |
| [[Chen2025-SecAlign]] | proposes-defence | ai_include / human:pending | ~ This opens up new avenues for attackers to manipulate the LLM via prompt injection. |
| [[Guo2025-Meta]] | proposes-defence | ai_include / human:pending | By scaling up training and evaluations, however, we find that SecAlign actually suffers from significant utility degradation, especially in agentic tasks where the threat of prompt injection is prominent. |
| [[Chang2026-Secpo]] | proposes-defence | ai_include / human:pending | We show an idealized reference model---an injection-invariant, utility-preserving oracle---can nevertheless be approximated, as its output distribution in training is interestingly accessible. |
| [[Li2026-Self]] | proposes-defence | ai_include / human:pending | ~ Large language model (LLM) agents are increasingly deployed in tool-augmented environments, but their reliance on external inputs makes them highly vulnerable to prompt injection attacks that can hijack task objectives. |
| [[Gungor2026-Copa]] | proposes-defence | ai_include / human:pending | We present COPA, a continual preference optimization framework that treats prompt-injection defense as a lifelong learning problem. |
| [[Wallace2024]] | proposes-defence | ai_include / human:pending | ~ Today's LLMs are susceptible to prompt injections, jailbreaks, and other attacks that allow adversaries to overwrite a model's original instructions with their own malicious prompts. |
| [[Chen2025-Early]] | proposes-defence | ai_include / human:pending | This paper documents early research conducted in 2022 on defending against prompt injection attacks in large language models, providing historical context for the evolution of this critical security domain. |
<!-- literature:end -->
