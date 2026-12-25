---
type: paper
citekey: Wu2025-Mailbox
title: "Your Mailbox Is Mine: Prompt Injection Attacks Against Real-World LLM Email Agents"
authors: ["Jiangrong Wu", "Yuhong Nan", "Jianliang Wu", "Zitong Yao", "Zesheng Shi", "Min Yang", "Zibin Zheng"]
year: 2025
venue: "arXiv"
doi: "10.48550/arxiv.2507.02699"
arxiv: "2507.02699"
url: "http://arxiv.org/abs/2507.02699v3"
source_kind: academic
peer_reviewed_heuristic: false
prisma_route: database_search
prisma_record_no: 1787
prisma_ai_screen: include
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Wu et al. 2025.** Your Mailbox Is Mine: Prompt Injection Attacks Against Real-World LLM Email Agents. arXiv. arXiv:2507.02699. doi:10.48550/arxiv.2507.02699

**PRISMA AI screen (include):** Prompt injection attacks against LLM email agents.

## Abstract (from the PRISMA record)

Large Language Model (LLM) email agents have emerged as pivotal autonomous assistants, serving as a critical root of trust for digital identity by managing sensitive communications and authentication workflows. Despite their importance, the prompt injection (PI) resilience of the real-world LLM email agent ecosystem remains poorly understood. Existing assessments largely rely on simulated environments or fragmented production case studies, while existing PI attacks mainly follow an instruction-takeover strategy that directly competes with the system prompt and the user's task. Our evaluation shows that such attacks are insufficient in email-agent settings: existing template-based prompt injection attack baselines achieve Attack Success Rates (ASRs) of only 4.58%-8.13%. In this paper, we propose Email-Specific Prompt Injection (ESPI), a new attack paradigm that manipulates how email agents interpret mailbox operational context. By combining Email Protocol State Masquerade and Camouflage Logic Chain, ESPI reframes attacker-desired mailbox operations as necessary remediation steps under forged email-operational states. We further develop ESPInspector, an automated black-box attack pipeline for analyzing and evaluating real-world email agents. Across 480 controlled attack trials, ESPI achieves 73.54% ASR, substantially outperforming all baselines. Further, ESPI successfully hijacks all 63 evaluated applications across 870 black-box instances, requiring only 1.84-1.89 attempts on average for the first successful hijack. Our responsible disclosure receives formal risk acknowledgment from 22 vendors and the assignment of 16 CVE IDs. Our research provides the first holistic map of security gaps in the real-world email agent ecosystems and highlights the urgent necessity for robust, state-verified security enhancement solutions.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[Email API]] | external_connection | demonstrates | In this paper, we propose Email-Specific Prompt Injection (ESPI), a new attack paradigm that manipulates how email agents interpret mailbox operational context. |
| [[Prompt injection in EmailGPT service]] | incident | related | In this paper, we propose Email-Specific Prompt Injection (ESPI), a new attack paradigm that manipulates how email agents interpret mailbox operational context. |
| [[Superhuman AI Email Exfiltration via Indirect Prompt Injection and Google Forms CSP Bypass]] | incident | related | In this paper, we propose Email-Specific Prompt Injection (ESPI), a new attack paradigm that manipulates how email agents interpret mailbox operational context. |
| [[Communications and Messaging]] | industry | demonstrates | In this paper, we propose Email-Specific Prompt Injection (ESPI), a new attack paradigm that manipulates how email agents interpret mailbox operational context. |
<!-- literature:end -->

<!-- user-notes -->
## Notes
