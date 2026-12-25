---
type: paper
citekey: Gao2026-Same
title: "Same Bytes, Different Authority: Reserved-Token Representations in Chat-Template Prompt Injection"
authors: ["Zhijun Gao", "Wanting Zhang", "Yunze Song", "Yan Zhan", "Shaobo Liu", "Mengkai Hou"]
year: 2026
venue: "CoRR"
doi: "10.48550/arxiv.2609.35932"
arxiv: "2609.35932"
url: "https://doi.org/10.48550/ARXIV.2609.35932"
source_kind: academic
peer_reviewed_heuristic: false
prisma_route: database_search
prisma_record_no: 978
prisma_ai_screen: include
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Gao et al. 2026.** Same Bytes, Different Authority: Reserved-Token Representations in Chat-Template Prompt Injection. CoRR. arXiv:2609.35932. doi:10.48550/arxiv.2609.35932

**PRISMA AI screen (include):** Chat-template prompt injection analysis.

## Abstract (from the PRISMA record)

Prompt injection against LLM agents becomes much stronger when the injected instruction is wrapped in the model's own chat template. A forged template marker such as <|im_start|> can reach the model either as a single reserved control token or as a sequence of ordinary subword tokens. The two decode to exactly the same text, and because tokenization runs on the server, the defender rather than the attacker decides which one the model receives. We use this to measure how much of the injected instruction's authority comes from the reserved token's learned representation. Encoding the forged markers as subwords, with the text held fixed and a control for the extra tokens this adds, lowers attack success on the InjecAgent benchmark by 39 to 66 percentage points on three of four open-weight families, and the gap carries over to multi-turn agent tasks in AgentDojo. On Qwen3-8B the gap is 8 points, because without reserved ids the model still recognises the forged turn from its text by reasoning; suppressing the reasoning block widens the gap to 50. The authority sits in the single learned vector at the marker position: the mean of the marker's subword vectors does not reproduce it, the vector of the nearest ordinary token restores the attack on Llama-3.1, and an adaptive attacker who searches for non-reserved markers finds such embedding neighbours on three of four families. In every base and instruction-tuned pair we test, instruction tuning strengthens the model's preference for reserved markers. The standard mitigation, a tokenizer option that encodes special tokens as ordinary subwords, applies only to tokens a configuration declares special, so in 33 of 67 distinct tokenizer configurations, covering 255 of the 400 most-downloaded chat models on Hugging Face, it leaves intact the tool-protocol tokens through which agents read untrusted tool output, and the gap persists on that channel.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[Markup and structure exploitation]] | attack_type | measures | ~ A forged template marker such as </im_start/> can reach the model either as a single reserved control token or as a sequence of ordinary subword tokens. |
<!-- literature:end -->

<!-- user-notes -->
## Notes
