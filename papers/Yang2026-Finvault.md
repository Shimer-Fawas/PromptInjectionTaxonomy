---
type: paper
citekey: Yang2026-Finvault
title: "FinVault: Benchmarking Financial Agent Safety in Execution-Grounded Environments"
authors: ["Zhi Yang", "Runguo Li", "Qiqi Qiang", "Jiashun Wang", "Fangqi Lou", "Mengping Li", "Dongpo Cheng", "Rui Xu", "Heng Lian", "Shuo Zhang", "Xiaolong Liang", "Xiaoming Huang", "Zheng Wei", "Zhaowei Liu", "Xin Guo", "Huacan Wang", "Ronghao Chen", "Liwen Zhang"]
year: 2026
venue: "arXiv"
doi: "10.48550/arxiv.2601.07853"
arxiv: "2601.07853"
url: "http://arxiv.org/abs/2601.07853v2"
source_kind: academic
peer_reviewed_heuristic: false
prisma_route: database_search
prisma_record_no: 505
prisma_ai_screen: needs_human
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Yang et al. 2026.** FinVault: Benchmarking Financial Agent Safety in Execution-Grounded Environments. arXiv. arXiv:2601.07853. doi:10.48550/arxiv.2601.07853

**PRISMA AI screen (needs_human):** Financial agent security benchmark systematically covering prompt injection and jailbreaking attacks.

## Abstract (from the PRISMA record)

Financial agents powered by large language models (LLMs) are increasingly deployed for investment analysis, risk assessment, and automated decision-making, where their abilities to plan, invoke tools, and manipulate mutable state introduce new security risks in high-stakes and highly regulated financial environments. However, existing safety evaluations largely focus on language-model-level content compliance or abstract agent settings, failing to capture execution-grounded risks arising from real operational workflows and state-changing actions. To bridge this gap, we propose FinVault, the first execution-grounded security benchmark for financial agents, comprising 31 regulatory case-driven sandbox scenarios with state-writable databases and explicit compliance constraints, together with 107 real-world vulnerabilities and 963 test cases that systematically cover prompt injection, jailbreaking, financially adapted attacks, as well as benign inputs for false-positive evaluation. Experimental results reveal that existing defense mechanisms remain ineffective in realistic financial agent settings, with average attack success rates (ASR) still reaching up to 50.0\% on state-of-the-art models and remaining non-negligible even for the most robust systems (ASR 6.7\%), highlighting the limited transferability of current safety designs and the need for stronger financial-specific defenses. Our code can be found at https://github.com/aifinlab/FinVault.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[Financial commitment made]] | result | measures | To bridge this gap, we propose FinVault, the first execution-grounded security benchmark for financial agents, comprising 31 regulatory case-driven sandbox scenarios with state-writable databases and explicit compliance constraints, together with 107 ... |
<!-- literature:end -->

<!-- user-notes -->
## Notes
