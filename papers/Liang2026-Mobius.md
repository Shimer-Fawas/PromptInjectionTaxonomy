---
type: paper
citekey: Liang2026-Mobius
title: "Mobius Injection: From One-Shot Prompt Injection to Sustained Resource Exhaustion in AI Agent Infrastructure"
authors: ["Zi Liang", "Ronghua Li", "Yanyun Wang", "Qingqing Ye", "Haibo Hu"]
year: 2026
venue: "arXiv"
doi: "10.48550/arxiv.2605.11442"
arxiv: "2605.11442"
url: "http://arxiv.org/abs/2605.11442v3"
source_kind: academic
peer_reviewed_heuristic: false
prisma_route: database_search
prisma_record_no: 740
prisma_ai_screen: include
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Liang et al. 2026.** Mobius Injection: From One-Shot Prompt Injection to Sustained Resource Exhaustion in AI Agent Infrastructure. arXiv. arXiv:2605.11442. doi:10.48550/arxiv.2605.11442

**PRISMA AI screen (include):** Attack composing indirect prompt injection for resource exhaustion.

## Abstract (from the PRISMA record)

Large Language Model (LLM) agents have emerged as key intermediaries, orchestrating complex interactions between human users and a wide range of digital services and LLM infrastructures. While prior research has extensively examined the security of LLMs and agents in isolation, the systemic risk of the agent acting as a disruptive "hub" within the user-agent-service chain remains largely overlooked. In this work, we expose a novel threat paradigm by introducing Mobius Injection, a sophisticated attack that weaponizes autonomous agents into zombie nodes to launch what we define as Agent-based and -Oriented DDoS (AbO-DDoS) attacks. Mobius Injection composes known indirect prompt injection and persistent agent components through a distinct structural mechanism named Semantic Closure, which induces sustained recursive execution of agent components through a single injection event. We demonstrate that this attack is lightweight for the adversary, can evade traditional volumetric DDoS monitors and input filters calibrated for low false-positive rates, and is highly configurable, allowing for surgical targeting of specific environments or model providers. To evaluate the real-world impact, we conduct extensive experiments across three representative claw-style agents and three mainstream coding agents, integrated with 12 frontier proprietary or open-weight LLMs. Our results demonstrate that Mobius Injection achieves substantial attack success across diverse tasks, driving single-node call amplification up to 51.0x. Under coordinated multi-node pressure, each infected node still drains about 123k--127k tokens on a shared five-GPU backend; benign request latency rises by abou 23x--24x, and coordinated infections eventually saturate shared capacity until benign traffic is effectively denied service.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[Resource and Rate Limiting]] | prevention_methodology | related | ~ Mobius Injection composes known indirect prompt injection and persistent agent components through a distinct structural mechanism named Semantic Closure, which induces sustained recursive execution of agent components through a single injection event. |
| [[Resources wasted or DDOS]] | result | demonstrates | ~ Mobius Injection composes known indirect prompt injection and persistent agent components through a distinct structural mechanism named Semantic Closure, which induces sustained recursive execution of agent components through a single injection event. |
<!-- literature:end -->

<!-- user-notes -->
## Notes
