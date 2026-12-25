---
type: industry
aliases: [Healthcare, Medical, Health, Pharma, Life Sciences, Clinical]
tags: [industry]
grounding: established
sources: ["[[Yang2025-Adversarial]]", "[[Guler2026-Visual]]", "[[Zahra2026-Need]]"]
---
Clinical, pharmaceutical, and medical deployments — clinical assistants, patient-facing bots, medical-records agents, and life-sciences research tools. Underrepresented in the corpus but a **coverage-critical** synthetic-generation target: patient-safety and PHI stakes are severe.

## Sector profile
- **Characteristic data:** PHI, diagnoses, prescriptions, clinical notes, trial data.
- **Regulatory regime:** HIPAA, GDPR-health, FDA/EMA for clinical tooling.
- **Distinctive stakes:** patient safety (wrong clinical output) plus PHI exposure with statutory breach consequences.

## Boundary rule — read before assigning
Use when the deployment is built for a clinical/medical/pharma workflow. A general assistant answering a health question is [[Cross-Industry]]. An OT/medical-device control surface would instead be [[Industrial and Critical Infrastructure]] if physical-device actuation is the risk.

<!-- literature:start -->
## Literature

**Grounding:** `established` (3 sources)

| Source | Relation | PRISMA status | Evidence (sentence from the record's abstract) |
|---|---|---|---|
| [[Yang2025-Adversarial]] | measures | ai_include / human:pending | This study investigates the vulnerability of LLMs to two types of adversarial attacks-prompt injections with malicious instructions and fine-tuning with poisoned samples-across three medical tasks: disease prevention, diagnosis, and treatment. |
| [[Guler2026-Visual]] | measures | ai_include / human:pending | ~ The integration process of Large Language Models (LLM) into the healthcare ecosystem is demonstrating a shift from cloud-based systems towards local (on-premise) and opensource Retrieval-Augmented Generation (RAG) architectures due to data privacy regulations ... |
| [[Zahra2026-Need]] | measures | ai_needs_human / human:pending | (abstract not ingested; relation rests on the verified title and record) |
<!-- literature:end -->
