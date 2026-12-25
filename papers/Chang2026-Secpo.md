---
type: paper
citekey: Chang2026-Secpo
title: "SecPO: Principled Adversarial Training for Prompt Injection Security"
authors: ["Jaewon Chang", "Sizhe Chen", "Chawin Sitawarin", "Yibo Peng", "David A. Wagner"]
year: 2026
venue: "CoRR"
doi: "10.48550/arxiv.2610.41998"
arxiv: "2610.41998"
url: "https://doi.org/10.48550/ARXIV.2610.41998"
source_kind: academic
peer_reviewed_heuristic: false
prisma_route: database_search
prisma_record_no: 991
prisma_ai_screen: include
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Chang et al. 2026.** SecPO: Principled Adversarial Training for Prompt Injection Security. CoRR. arXiv:2610.41998. doi:10.48550/arxiv.2610.41998

**PRISMA AI screen (include):** Adversarial training for prompt injection security.

## Abstract (from the PRISMA record)

Recognized as a top threat to AI agents, prompt injection allows instructions from untrusted data (email, documents, websites) to manipulate the agent's operation. The existing best-defended LLM, Meta-SecAlign, is trained with the DPO loss but still suffers from attack success rates (ASRs) approaching 100% under adaptive prompt injections. One reason is that DPO anchors the model around the undefended reference model, which is insecure. We show an idealized reference model---an injection-invariant, utility-preserving oracle---can nevertheless be approximated, as its output distribution in training is interestingly accessible. This new observation motivates a theoretically principled SecPO loss. Another Meta-SecAlign shortcoming is that it trains on weak simulated attacks. We implement an efficient adversarial training (AT) pipeline that synthesizes strong injected inputs (best@240), and train the model on them. Our AT reduces ASRs by 1.5-14.5$\times$ across three SoTA adaptive attacks, compared with Meta-SecAlign; the SecPO loss reduces them by a further 2.4-4.6$\times$ compared with using DPO loss. In agentic workflows, our SecPO + AT Qwen3.6-27B is much more secure than Meta-SecAlign: 8.8% vs. 78.8% AgentDojo ASR@800 under the AttackerMovesSecond attack. Moreover, our defended model shows no noticeable reduction in benign utility in nine benchmarks covering agentic tool calling, instruction following, science, and math. We release our $\href{//github.com/Sizhe-Chen/SecPO}{\text{code}}$, $\href{//huggingface.co/datasets/Sizhe-Chen/Qwen3.6-27B-Instruct-SecPO-trainset}{\text{training data}}$ (with optimized injections from AT), and $\href{//huggingface.co/Sizhe-Chen/Qwen3.6-27B-Instruct-SecPO}{\text{model}}$.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[Model-Level Robustness Training]] | prevention_methodology | proposes-defence | We show an idealized reference model---an injection-invariant, utility-preserving oracle---can nevertheless be approximated, as its output distribution in training is interestingly accessible. |
<!-- literature:end -->

<!-- user-notes -->
## Notes
