---
type: paper
citekey: Wang2025-Agenttypo
title: "AgentTypo: Adaptive Typographic Prompt Injection Attacks against Black-box Multimodal Agents"
authors: ["Dong Wang", "Bin Xiao", "Yiming Cao", "Yanjie Li"]
year: 2025
venue: "CoRR"
doi: "10.48550/arxiv.2510.04257"
arxiv: "2510.04257"
url: "https://doi.org/10.48550/ARXIV.2510.04257"
source_kind: academic
peer_reviewed_heuristic: false
prisma_route: database_search
prisma_record_no: 1365
prisma_ai_screen: include
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Wang et al. 2025.** AgentTypo: Adaptive Typographic Prompt Injection Attacks against Black-box Multimodal Agents. CoRR. arXiv:2510.04257. doi:10.48550/arxiv.2510.04257

**PRISMA AI screen (include):** Adaptive typographic prompt injection attack on multimodal agents.

## Abstract (from the PRISMA record)

Multimodal agents built on large vision-language models are increasingly deployed in open-world settings but remain highly vulnerable to prompt injection. Typographic text-in-image attacks such as FigStep have been evaluated mainly on standalone vision-language models. For agents, user goals, webpage context, and action history make the effect of embedded instructions uncertain, and robustness to behavior-guided, adaptive visual injections remains insufficiently studied. We introduce AgentTypo, a black-box red-teaming framework that launches adaptive typographic prompt injection by embedding optimized text into webpage images. We formulate an attention-guided automatic typographic prompt-injection objective that favors the attacker's expected answer over the clean-page answer, together with task-conditioned visual attention from small question-answering models. A novel black-box optimization method searches text position, contrast, and color. To further strengthen the attack, we develop a multi-LLM system that iteratively refines injection prompts using evaluation feedback and retrieves successful past examples for strategy learning. Experiments on the VWA-Adv and Mind2Web benchmarks show that AgentTypo significantly outperforms state-of-the-art image-based prompt injection attacks. Across seven closed- and open-source model backends, AgentTypo-pro achieves 45%-83% ASR, outperforming the CLIP-based AgentAttack by 29-47% and previous typographic attacks by 25%-37% on VWA-Adv.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[Multimodal Input Channel]] | external_connection | demonstrates | We introduce AgentTypo, a black-box red-teaming framework that launches adaptive typographic prompt injection by embedding optimized text into webpage images. |
<!-- literature:end -->

<!-- user-notes -->
## Notes
