---
type: paper
citekey: Wang2025-Manipulating
title: "Manipulating Multimodal Agents via Cross-Modal Prompt Injection"
authors: ["Wang L.", "Ying Z.", "Zhang T.", "Liang S.", "Hu S.", "Zhang M.", "Liu A.", "Liu X."]
year: 2025
venue: "MM 2025 - Proceedings of the 33rd ACM International Conference on Multimedia, Co-Located with MM 2025"
doi: "10.1145/3746027.3755211"
arxiv: "2504.14348"
url: "https://www.scopus.com/pages/publications/105024079046?origin=resultslist"
source_kind: academic
peer_reviewed_heuristic: true
prisma_route: database_search
prisma_record_no: 1565
prisma_ai_screen: include
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Wang et al. 2025.** Manipulating Multimodal Agents via Cross-Modal Prompt Injection. MM 2025 - Proceedings of the 33rd ACM International Conference on Multimedia, Co-Located with MM 2025. arXiv:2504.14348. doi:10.1145/3746027.3755211

**PRISMA AI screen (include):** Proposes cross-modal prompt injection attack against multimodal agents.

## Abstract (from the PRISMA record)

The emergence of multimodal large language models has redefined the agent paradigm by integrating language and vision modalities with external data sources, enabling agents to better interpret human instructions and execute increasingly complex tasks. However, in this paper, we identify a critical yet previously overlooked security vulnerability in multimodal agents: cross-modal prompt injection attacks. To exploit this vulnerability, we propose CrossInject, a novel attack framework in which attacker embeds adversarial perturbations across multiple modalities to align with target malicious content, allowing external instructions to hijack the agents' decision-making process and execute unauthorized tasks. Our approach incorporates two key coordinated components. First, we introduce Visual Latent Alignment, where we optimize adversarial features to the malicious instructions in the visual embedding space based on a text-to-image generative model, ensuring that adversarial images subtly encode cues for malicious task execution. Subsequently, we present Textual Guidance Enhancement, where a large language model is leveraged to construct the black-box defensive system prompt through adversarial meta-prompting and generate a malicious textual command based on it that steers the agents' output toward better compliance with attacker's requests. Extensive experiments demonstrate that our method outperforms state-of-the-art attacks, achieving at least a +30.1% increase in attack success rates across diverse tasks. Furthermore, we validate our attack's effectiveness in real-world multimodal autonomous agents, highlighting its potential implications for safety-critical applications. Code can be found in https://github.com/Larry0454/CrossInject.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[Multimodal Input Channel]] | external_connection | demonstrates | However, in this paper, we identify a critical yet previously overlooked security vulnerability in multimodal agents: cross-modal prompt injection attacks. |
<!-- literature:end -->

<!-- user-notes -->
## Notes
