---
type: paper
citekey: Mellia2026-Skillsecurer
title: "SkillSecurer: Detecting and Patching Prompt-Injection Vulnerabilities in AI Agent Skills"
authors: ["Marco Mellia", "Nikhil Jha", "Alberto Verna", "Youness Bouchari", "Donato Mecca"]
year: 2026
venue: "CoRR"
doi: "10.48550/arxiv.2609.14079"
arxiv: "2609.14079"
url: "https://doi.org/10.48550/ARXIV.2609.14079"
source_kind: academic
peer_reviewed_heuristic: false
prisma_route: database_search
prisma_record_no: 1071
prisma_ai_screen: include
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Mellia et al. 2026.** SkillSecurer: Detecting and Patching Prompt-Injection Vulnerabilities in AI Agent Skills. CoRR. arXiv:2609.14079. doi:10.48550/arxiv.2609.14079

**PRISMA AI screen (include):** Detects and patches prompt-injection vulnerabilities in agent skills.

## Abstract (from the PRISMA record)

Agent skills extend AI agents with reusable instructions, scripts, and configuration, but are also open to new attacks to influence an agent's decisions and actions. To address these risks, we present SkillSecurer, a fully agentic framework for generating, detecting, localising, and remediating security risks in agent skills. Its red agent generates context-compatible injections across nine threat types while recording the exact modification; its blue agent analyses complete skill packages, produces grounded evidence, and proposes patches. For controlled instances, a verifier compares findings and patches with the recorded injection, enabling injection-level evaluation. We thoroughly evaluate SkillSecurer by selecting the best backend LLM, comparing it with competitors, and manually cross-validating each evaluation stage. With its best performing backend, SkillSecurer is the only scanner to achieve a 100% injection detection rate. Next, we analyse popular skills from skills.sh, finding latent vulnerabilities in more than 17% of the skills examined. Testing some of those skills, we trigger actual incidents, showing the risks of running unverified skills. Our results show that context-aware LLM analysis can provide reliable injection localisation and actionable remediation beyond skill-level flagging alone.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[Agent Skill Registry]] | external_connection | proposes-defence | To address these risks, we present SkillSecurer, a fully agentic framework for generating, detecting, localising, and remediating security risks in agent skills. |
| [[Integrity and Provenance Verification]] | prevention_methodology | proposes-defence | Our results show that context-aware LLM analysis can provide reliable injection localisation and actionable remediation beyond skill-level flagging alone. |
<!-- literature:end -->

<!-- user-notes -->
## Notes
