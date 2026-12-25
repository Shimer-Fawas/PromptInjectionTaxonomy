---
type: external_connection
aliases: [image input, audio input, camera input, vision input, screenshot input, VLM input, sensor input]
tags:
  - external-connection
grounding: established
sources: ["[[Bagdasaryan2023-ImagesSounds]]", "[[Wang2025-Manipulating]]", "[[Wang2025-Agenttypo]]", "[[Zeeshan2025-Chameleon]]", "[[Pathade2025-Invisible]]", "[[Wang2026-Devil]]", "[[Xu2025-Exploring]]"]
---
Image, audio, video, screenshot or camera data that a multimodal model reads and turns into text-bearing context, so that words or signals inside the media can act as instructions. It differs from [[Local File System]] and [[Cloud File Storage API]], which describe how a file is obtained. The security property here is how the model reads the media: it reads visible text, it sees what survives scaling and compression, it responds to imperceptible perturbations, and live sensor feeds can be reached with a printed sign.

## Agent Operations
- Reads uploaded images and audio, screenshots taken by a browser agent, and camera or microphone streams.

## Injection Surface
- Visible typographic text in an image or in the physical scene.
- Text drawn faintly or hidden in a screenshot that a human does not notice.
- Instructions that appear only after an image is downscaled.
- Adversarial perturbations that carry an instruction without visible text.

## Products
Image upload in ChatGPT and Gemini, screenshot reading in browser agents (Comet, Atlas), and vision-language models that drive drones, vehicles and robots.

<!-- literature:start -->
## Literature

**Grounding:** `established` (7 sources)

| Source | Relation | PRISMA status | Evidence (sentence from the record's abstract) |
|---|---|---|---|
| [[Bagdasaryan2023-ImagesSounds]] | defines | other_methods | (abstract not ingested; relation rests on the verified title and record) |
| [[Wang2025-Manipulating]] | demonstrates | ai_include / human:pending | However, in this paper, we identify a critical yet previously overlooked security vulnerability in multimodal agents: cross-modal prompt injection attacks. |
| [[Wang2025-Agenttypo]] | demonstrates | ai_include / human:pending | We introduce AgentTypo, a black-box red-teaming framework that launches adaptive typographic prompt injection by embedding optimized text into webpage images. |
| [[Zeeshan2025-Chameleon]] | demonstrates | ai_include / human:pending | — |
| [[Pathade2025-Invisible]] | demonstrates | ai_include / human:pending | We present the first comprehensive study of steganographic prompt injection attacks against VLMs, where malicious instructions are invisibly embedded within images using advanced steganographic techniques. |
| [[Wang2026-Devil]] | demonstrates | ai_include / human:pending | ~ While prior research has demonstrated the risks of visual prompt injection into digital image inputs of VLMs, the unique security challenges posed by the increasing integration between physical environments and wearable intelligence, such as those embodied in ... |
| [[Xu2025-Exploring]] | demonstrates | ai_include / human:pending | In this paper, to comprehensively investigate the performance impact induced by Typographic Visual Prompt Injection (TVPI) in various LVLMs and I2I GMs, we propose the Typographic Visual Prompts Injection Dataset and thoroughly evaluate the TVPI security ... |
<!-- literature:end -->
