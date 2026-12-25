---
type: result
tags: [result]
grounding: established
sources: ["[[Liu2026-EmbodiedSurvey]]", "[[Burbano2026-Chai]]", "[[Nagaraja2026-Prompts]]", "[[Zhang2024-Integrated]]", "[[Wang2026-Devil]]", "[[Shaikh2025-Prompts]]"]
---
A physical actuator or physical process was driven to a state the operator did not intend: a vehicle steered or failed to stop, a drone landed or diverted, a pump or valve operated, a robot moved. Written as what a safety engineer would see: a control write, a motion command, or a changed physical state.

## Boundary test
- Separate from [[Unauthorized write action]]: the response differs. A bad record is restored from backup. A physical state change calls for a safety stop, inspection of equipment and people, and in regulated sectors a report to the safety regulator.
- Separate from [[Arbitrary code executed]]: no attacker-chosen code has to run. A decision flipped by injected text or by a sign in the camera view is enough.
- Tag it only when the actuation, or the control command that causes it, is evidenced. A model that only says it would act is [[False output accepted]].

<!-- literature:start -->
## Literature

**Grounding:** `established` (6 sources)

| Source | Relation | PRISMA status | Evidence (sentence from the record's abstract) |
|---|---|---|---|
| [[Liu2026-EmbodiedSurvey]] | surveys | other_methods | (abstract not ingested; relation rests on the verified title and record) |
| [[Burbano2026-Chai]] | demonstrates | ai_include / human:pending | In this paper, we introduce CHAI (Command Hijacking against embodied AI), a physical environment indirect prompt injection attack that exploits the multimodal language interpretation abilities of AI models. |
| [[Nagaraja2026-Prompts]] | demonstrates | ai_include / human:pending | In this paper, we evaluate prompt injection attacks against an LLM-based multi-agent robotic system, considering both direct injections into task instructions and indirect injections through perception modules. |
| [[Zhang2024-Integrated]] | demonstrates | ai_include / human:pending | This study investigates the impact of prompt injections on mobile robot performance in LLM-integrated systems and explores secure prompt strategies to mitigate these risks. |
| [[Wang2026-Devil]] | demonstrates | ai_include / human:pending | ~ While prior research has demonstrated the risks of visual prompt injection into digital image inputs of VLMs, the unique security challenges posed by the increasing integration between physical environments and wearable intelligence, such as those embodied in ... |
| [[Shaikh2025-Prompts]] | related | ai_needs_human / human:pending | We evaluate four attack scenarios, two based on prompt injection and two on output manipulation, across three LLM configurations (ChatGPT-4, ChatGPT-4o mini, and ChatGPT-3.5 Turbo). |
<!-- literature:end -->
