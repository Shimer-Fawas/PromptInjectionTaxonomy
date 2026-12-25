---
type: paper
citekey: Shaikh2025-Prompts
title: "From Prompts to Motors: Man-in-the-Middle Attacks on LLM-Enabled Vacuum Robots"
authors: ["Shaikh A.", "Varol A.", "Virkki J."]
year: 2025
venue: "IEEE Access"
doi: "10.1109/access.2025.3595424"
arxiv: ""
url: "https://www.scopus.com/pages/publications/105013037485?origin=resultslist"
source_kind: academic
peer_reviewed_heuristic: true
prisma_route: database_search
prisma_record_no: 1486
prisma_ai_screen: needs_human
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Shaikh et al. 2025.** From Prompts to Motors: Man-in-the-Middle Attacks on LLM-Enabled Vacuum Robots. IEEE Access. doi:10.1109/access.2025.3595424

**PRISMA AI screen (needs_human):** Studies attacks on LLM robot including two prompt-injection-based scenarios via injected messages.

## Abstract (from the PRISMA record)

The integration of large language models (LLMs) into robotic platforms is transforming human–robot interaction by enabling more natural communication and adaptive task execution. However, this advancement also introduces new security vulnerabilities, particularly in networked environments. In this study, we present a systematic analysis of man-in-the-middle (MITM) attacks targeting an LLM-enabled vacuum robot. Our research follows a three-phase development process: (1) command-line simulation of LLM–robot interactions, (2) tabletop setup, and (3) implementation of a physical robot using a commercial vacuum platform enhanced with a Raspberry Pi–hosted ChatGPT application programming interface (API) and you only look once (YOLO, v8) object detection. We define a gray-box threat model in which an attacker can intercept, inject, and manipulate JavaScript object notation (JSON)-formatted messages exchanged between the robot and the LLM. We evaluate four attack scenarios, two based on prompt injection and two on output manipulation, across three LLM configurations (ChatGPT-4, ChatGPT-4o mini, and ChatGPT-3.5 Turbo). While prior work on LLM security assumes secure communication channels and overlooks networklevel threats, our experimental results demonstrate that a remote attacker can bypass safety protocols, override motor commands, and deliver deceptive feedback to users, ultimately leading to unsafe robot behavior. These findings reveal a critical and underexplored attack surface in LLM-integrated robotic systems and highlight the urgent need for secure-by-design communication architectures.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[Industrial and Critical Infrastructure]] | industry | demonstrates | In this study, we present a systematic analysis of man-in-the-middle (MITM) attacks targeting an LLM-enabled vacuum robot. |
| [[Physical-world action induced]] | result | related | We evaluate four attack scenarios, two based on prompt injection and two on output manipulation, across three LLM configurations (ChatGPT-4, ChatGPT-4o mini, and ChatGPT-3.5 Turbo). |
<!-- literature:end -->

<!-- user-notes -->
## Notes
