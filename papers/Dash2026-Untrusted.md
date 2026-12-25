---
type: paper
citekey: Dash2026-Untrusted
title: "From Untrusted Input to Trusted Memory: A Systematic Study of Memory Poisoning Attacks in LLM Agents"
authors: ["Pritam Dash", "Tongyu Ge", "Aditi Jain", "Tanmay Shah", "Zhiwei Shang"]
year: 2026
venue: "arXiv"
doi: "10.48550/arxiv.2606.04329"
arxiv: "2606.04329"
url: "http://arxiv.org/abs/2606.04329v2"
source_kind: academic
peer_reviewed_heuristic: false
prisma_route: database_search
prisma_record_no: 534
prisma_ai_screen: needs_human
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Dash et al. 2026.** From Untrusted Input to Trusted Memory: A Systematic Study of Memory Poisoning Attacks in LLM Agents. arXiv. arXiv:2606.04329. doi:10.48550/arxiv.2606.04329

**PRISMA AI screen (needs_human):** Memory poisoning via untrusted input at inference time, compared against prompt injection defenses.

## Abstract (from the PRISMA record)

Memory is a core component of AI agents, enabling them to accumulate knowledge across interactions and improve performance. However, persistent memory introduces the risk of memory poisoning, where a single adversarial memory write can exert long-term influence over agent behavior. We present a systematic study of memory poisoning in LLM-based agents. We identify four memory write channels and nine structural vulnerabilities in model capabilities, system prompt design, and agent system architecture that make these channels exploitable. Based on these vulnerabilities, we develop a taxonomy of six classes of memory poisoning attacks. Furthermore, we design MPBench -- a benchmark for evaluating memory poisoning attacks, and show that agents designed to write and retrieve memory more aggressively are more exploitable. We also show that existing prompt injection defenses fail to cover memory poisoning attacks. Our findings provide a foundation for understanding and mitigating memory poisoning attacks against AI agents.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[Memory poisoning]] | attack_type | measures | We present a systematic study of memory poisoning in LLM-based agents. |
| [[Long-Term Agent Memory]] | external_connection | measures | We present a systematic study of memory poisoning in LLM-based agents. |
| [[Gemini Long-Term Memory Poisoning via Indirect Injection]] | incident | related | We present a systematic study of memory poisoning in LLM-based agents. |
| [[Microsoft AI Recommendation Poisoning — Hidden URL Instructions Manipulate Persistent AI Memory for Commercial Gain]] | incident | related | We present a systematic study of memory poisoning in LLM-based agents. |
| [[ZombieAgent — ChatGPT Memory Backdoor and Persistent Data Exfiltration]] | incident | related | We present a systematic study of memory poisoning in LLM-based agents. |
<!-- literature:end -->

<!-- user-notes -->
## Notes
