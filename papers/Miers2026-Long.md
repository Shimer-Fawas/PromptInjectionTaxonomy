---
type: paper
citekey: Miers2026-Long
title: "Combining Long-Term Memory and LLMs Comes at a High Cost: From Prompt Injection to Persistent Compromise"
authors: ["Charles Miers", "Victor Takashi Hayashi", "Pedro Henrique Barcha Correia", "Marcos A. Simplício Jr.", "Giovanni M. Martignago", "Matheus Azevedo de Sá", "Paulo H. Gomes de Senna"]
year: 2026
venue: "CoRR"
doi: "10.48550/arxiv.2610.28810"
arxiv: "2610.28810"
url: "https://doi.org/10.48550/ARXIV.2610.28810"
source_kind: academic
peer_reviewed_heuristic: false
prisma_route: database_search
prisma_record_no: 324
prisma_ai_screen: include
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Miers et al. 2026.** Combining Long-Term Memory and LLMs Comes at a High Cost: From Prompt Injection to Persistent Compromise. CoRR. arXiv:2610.28810. doi:10.48550/arxiv.2610.28810

**PRISMA AI screen (include):** Studies memory injection as persistent prompt injection across LLM services.

## Abstract (from the PRISMA record)

The widespread adoption of generative artificial intelligence in recent years has brought a parallel rise in prompt injection and jailbreak attacks. By embedding malicious instructions, these exploits manipulate language models to bypass intended behavior and operational boundaries. In traditional chatbots, such attacks are confined to a single session because state memory is not preserved across conversations. However, persistent memory features in modern conversational interfaces enable cross-session attack propagation, establishing a threat vector known as memory injection. This work explores this emerging vulnerability in leading LLM-as-a-service platforms, highlighting its real-world severity and the need for countermeasures. While existing literature focuses on violations tailored to specific platform features, we present a general threat model. We demonstrate that all NIST attack goals are collectively achievable across ChatGPT Instant 5.3, Claude Sonnet 4.6, and Gemini 3 Flash under this model. We also show that memory injections can exploit multiple attack vectors, including personal memories, projects, skills, organization instructions, and Model Context Protocol (MCP)-connected resources. Our findings reveal that all evaluated services can be manipulated to persistently spread disinformation, generate harmful content, or simulate offline unresponsiveness, even in fresh sessions. In the particular case of Claude, shared-memory features allow an attacker to compromise multiple users within an organization and also exfiltrate user prompts. To address these vulnerabilities, we derive defense mechanisms from our proposed threat model and foundational cybersecurity principles. Our analysis indicates that nearly half of these mitigations remain unimplemented across the target services. Datasets and attack artifacts are available at https://github.com/PedroBarcha/Memory-injection.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[Memory poisoning]] | attack_type | demonstrates | ~ In traditional chatbots, such attacks are confined to a single session because state memory is not preserved across conversations. |
| [[Long-Term Agent Memory]] | external_connection | demonstrates | ~ In traditional chatbots, such attacks are confined to a single session because state memory is not preserved across conversations. |
| [[ChatGPT Custom Instructions Persistent Exfiltration]] | incident | related | Our findings reveal that all evaluated services can be manipulated to persistently spread disinformation, generate harmful content, or simulate offline unresponsiveness, even in fresh sessions. |
| [[ChatGPT Memory Poisoning ZombAI C2 Remote Control]] | incident | related | Our findings reveal that all evaluated services can be manipulated to persistently spread disinformation, generate harmful content, or simulate offline unresponsiveness, even in fresh sessions. |
| [[ChatGPT Memory Poisoning via Prompt Injection — Initial Disclosure]] | incident | related | Our findings reveal that all evaluated services can be manipulated to persistently spread disinformation, generate harmful content, or simulate offline unresponsiveness, even in fresh sessions. |
| [[ChatGPT SpAIware — Persistent Cross-Session Exfiltration via Memory Poisoning]] | incident | related | Our findings reveal that all evaluated services can be manipulated to persistently spread disinformation, generate harmful content, or simulate offline unresponsiveness, even in fresh sessions. |
<!-- literature:end -->

<!-- user-notes -->
## Notes
