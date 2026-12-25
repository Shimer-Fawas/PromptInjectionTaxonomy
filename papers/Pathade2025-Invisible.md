---
type: paper
citekey: Pathade2025-Invisible
title: "Invisible Injections: Exploiting Vision-Language Models Through Steganographic Prompt Embedding"
authors: ["Chetan Pathade"]
year: 2025
venue: "CoRR"
doi: "10.48550/arxiv.2507.22304"
arxiv: "2507.22304"
url: "https://doi.org/10.48550/ARXIV.2507.22304"
source_kind: academic
peer_reviewed_heuristic: false
prisma_route: database_search
prisma_record_no: 1530
prisma_ai_screen: include
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Pathade 2025.** Invisible Injections: Exploiting Vision-Language Models Through Steganographic Prompt Embedding. CoRR. arXiv:2507.22304. doi:10.48550/arxiv.2507.22304

**PRISMA AI screen (include):** Studies steganographic prompt injection attacks on vision-language models.

## Abstract (from the PRISMA record)

Vision-language models (VLMs) have revolutionized multimodal AI applications but introduce novel security vulnerabilities that remain largely unexplored. We present the first comprehensive study of steganographic prompt injection attacks against VLMs, where malicious instructions are invisibly embedded within images using advanced steganographic techniques. Our approach demonstrates that current VLM architectures can inadvertently extract and execute hidden prompts during normal image processing, leading to covert behavioral manipulation. We develop a multi-domain embedding framework combining spatial, frequency, and neural steganographic methods, achieving an overall attack success rate of 24.3% (plus or minus 3.2%, 95% CI) across leading VLMs including GPT-4V, Claude, and LLaVA, with neural steganography methods reaching up to 31.8%, while maintaining reasonable visual imperceptibility (PSNR greater than 38 dB, SSIM greater than 0.94). Through systematic evaluation on 12 diverse datasets and 8 state-of-the-art models, we reveal moderate but meaningful vulnerabilities in current VLM architectures and propose effective countermeasures. Our findings have significant implications for VLM deployment in security-critical applications and highlight the need for proportionate multimodal AI security frameworks.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[Invisible text injection]] | attack_type | demonstrates | We present the first comprehensive study of steganographic prompt injection attacks against VLMs, where malicious instructions are invisibly embedded within images using advanced steganographic techniques. |
| [[Multimodal Input Channel]] | external_connection | demonstrates | We present the first comprehensive study of steganographic prompt injection attacks against VLMs, where malicious instructions are invisibly embedded within images using advanced steganographic techniques. |
<!-- literature:end -->

<!-- user-notes -->
## Notes
