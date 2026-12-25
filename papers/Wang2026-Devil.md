---
type: paper
citekey: Wang2026-Devil
title: "Devil in the Lens: Analyzing and Defending Physical Prompt Injection Against Vision-Language Models on Wearable Devices"
authors: ["Hao Wang", "Yaxin Li", "Shuhao Zhang", "Yan Long", "Yanda Shao"]
year: 2026
venue: "CoRR"
doi: "10.48550/arxiv.2607.10269"
arxiv: "2607.10269"
url: "https://doi.org/10.48550/ARXIV.2607.10269"
source_kind: academic
peer_reviewed_heuristic: false
prisma_route: database_search
prisma_record_no: 411
prisma_ai_screen: include
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Wang et al. 2026.** Devil in the Lens: Analyzing and Defending Physical Prompt Injection Against Vision-Language Models on Wearable Devices. CoRR. arXiv:2607.10269. doi:10.48550/arxiv.2607.10269

**PRISMA AI screen (include):** Analyses and defends against physical prompt injection on vision-language models.

## Abstract (from the PRISMA record)

Vision-Language Models (VLMs) are rapidly deployed on human-facing wearable devices such as smart glasses to enable multimodal perception and AI-assisted decision-making. While prior research has demonstrated the risks of visual prompt injection into digital image inputs of VLMs, the unique security challenges posed by the increasing integration between physical environments and wearable intelligence, such as those embodied in VLM-enabled AI glasses, remain underexplored. Toward understanding and modeling such threats, our work characterizes how malicious textual information embedded in physical environments introduces a high-priority visual channel for indirect prompt injection, where scene texts that hinder or evade human perception could hijack VLM models' behavior. Such \textit{Physical Prompt Injection Attacks} can not only disrupt normal tasks of VLM-enabled wearable devices, but also steer models to produce profane, biased, or even untruthful outputs. Using physically captured photos from AI glasses in over 200 real-world environments, our analysis identifies 6 representative threat vectors of physically injected prompts, and further evaluates their impacts on 12 VLM models. Results show that these attacks consistently manipulate model outputs across integrity- and safety-critical tasks, achieving attack success rates of up to 96\% and 60\% in simulated and real-world settings. Our analysis confirms that multiple models exhibit excessive blind trust in environmental text, ignoring the actual visual context and producing completely opposite summaries or directives. We further propose two targeted defense strategies, including a mask-based external filter and a semantic-vector-based internal detector, to effectively reduce the success rate and safety impact of these attacks.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[Multimodal Input Channel]] | external_connection | demonstrates | ~ While prior research has demonstrated the risks of visual prompt injection into digital image inputs of VLMs, the unique security challenges posed by the increasing integration between physical environments and wearable intelligence, such as those embodied in ... |
| [[Physical-world action induced]] | result | demonstrates | ~ While prior research has demonstrated the risks of visual prompt injection into digital image inputs of VLMs, the unique security challenges posed by the increasing integration between physical environments and wearable intelligence, such as those embodied in ... |
<!-- literature:end -->

<!-- user-notes -->
## Notes
