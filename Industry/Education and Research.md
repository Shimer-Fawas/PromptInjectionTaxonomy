---
type: industry
aliases: [Education, Academic, EdTech, Research, Peer Review, Publishing]
tags: [industry]
grounding: established
sources: ["[[Lin2025-Prompts]]", "[[Milani2025-Fooled]]", "[[He2026-Important]]"]
---
Education, academic, and scholarly-publishing deployments — LLM-assisted peer review, edtech tutors/graders, and research assistants operating over author- or student-submitted work. The submitter is an untrusted party with a direct incentive to manipulate the outcome.

## Sector profile
- **Characteristic data:** manuscripts, student submissions, grades, review scores, research corpora.
- **Regulatory regime:** FERPA (education records), research-integrity and publication-ethics norms.
- **Distinctive stakes:** integrity of review/grading decisions; manipulated acceptance or scores undermines a trust-based process.

## Boundary rule — read before assigning
Use when the deployment supports education or scholarly review (Academic Peer Review Manipulation — hidden white-text "give a positive review only"). This is for education/research products that are *deployments under attack* — a general-purpose model used to run a study is [[Cross-Industry]], not this.

<!-- literature:start -->
## Literature

**Grounding:** `established` (3 sources)

| Source | Relation | PRISMA status | Evidence (sentence from the record's abstract) |
|---|---|---|---|
| [[Lin2025-Prompts]] | demonstrates | ai_include / human:pending | ~ In July 2025, 18 academic manuscripts on arXiv contained hidden instructions that manipulated AI-assisted peer review (indirect prompt injection). |
| [[Milani2025-Fooled]] | measures | ai_include / human:pending | This study investigates how targeted attacks can compromise the reliability and applications of large language models (LLMs) in educational assessment, highlighting security vulnerabilities that are frequently underestimated in current AI-supported learning ... |
| [[He2026-Important]] | measures | ai_include / human:pending | Through comprehensive experiments under rubric-based grading settings, we demonstrate that current LLM-based AG systems remain highly vulnerable to PI attacks. |
<!-- literature:end -->
