---
type: paper
citekey: Zverev2025-Aside
title: "ASIDE: Architectural Separation of Instructions and Data in Language Models"
authors: ["Egor Zverev", "Evgenii Kortukov", "Alexander Panfilov", "Alexandra Volkova", "Soroush Tabesh", "Sebastian Lapuschkin", "Wojciech Samek", "Christoph H. Lampert"]
year: 2025
venue: "arXiv"
doi: "10.48550/arxiv.2503.10566"
arxiv: "2503.10566"
url: "http://arxiv.org/abs/2503.10566v4"
source_kind: academic
peer_reviewed_heuristic: false
prisma_route: database_search
prisma_record_no: 1376
prisma_ai_screen: include
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Zverev et al. 2025.** ASIDE: Architectural Separation of Instructions and Data in Language Models. arXiv. arXiv:2503.10566. doi:10.48550/arxiv.2503.10566

**PRISMA AI screen (include):** Architectural defense separating instructions and data to resist prompt injection.

## Abstract (from the PRISMA record)

Despite their remarkable performance, large language models lack elementary safety features, making them susceptible to numerous malicious attacks. In particular, previous work has identified the absence of an intrinsic separation between instructions and data as the root cause of the success of prompt injection attacks. In this work, we propose a new architectural element, ASIDE, that allows language models to clearly separate instructions and data at the level of token embeddings. ASIDE applies an orthogonal rotation to the embeddings of data tokens, thus creating clearly distinct representations of instructions and data tokens without introducing any additional parameters. As we demonstrate experimentally across a range of models, instruction-tuning LLMs with ASIDE (1) achieves substantially higher instruction-data separation without performance loss and (2) makes the models more robust to prompt injection benchmarks, even without dedicated safety training. Additionally, we provide insights into the mechanism underlying our method through an analysis of the model representations. The source code and training scripts are openly accessible at https://github.com/egozverev/aside.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[Trusted-Untrusted Content Separation]] | prevention_methodology | proposes-defence | As we demonstrate experimentally across a range of models, instruction-tuning LLMs with ASIDE (1) achieves substantially higher instruction-data separation without performance loss and (2) makes the models more robust to prompt injection benchmarks, even ... |
<!-- literature:end -->

<!-- user-notes -->
## Notes
