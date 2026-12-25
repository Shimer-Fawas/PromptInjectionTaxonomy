---
type: industry
aliases: [HR, Human Resources, Recruiting, Hiring, HRMS, Talent]
tags: [industry]
grounding: established
sources: ["[[Tan2026-Measuring]]", "[[Aminou2025-Ignore]]", "[[Ponce2026-Resumes]]"]
---
Hiring, recruiting, and workforce-management deployments — résumé/CV screeners, applicant ranking, and HRMS/HCM assistants. The applicant is an untrusted party who directly authors the content the screener reads.

## Sector profile
- **Characteristic data:** candidate PII, résumés, salary/benefits, performance and employment records.
- **Regulatory regime:** EEOC/anti-discrimination and hiring-fairness rules, GDPR, sector labour law.
- **Distinctive stakes:** manipulated hiring decisions and fairness/bias harms; the applicant benefits directly from a successful injection.

## Boundary rule — read before assigning
Use when the deployment screens or manages people-data (Résumé Hidden-Text Injection vs AI hiring screeners). If HR is just one connected system an enterprise agent touches, prefer [[Enterprise SaaS and Productivity]]; use this when recruiting/HR *is* the deployment's purpose.

<!-- literature:start -->
## Literature

**Grounding:** `established` (3 sources)

| Source | Relation | PRISMA status | Evidence (sentence from the record's abstract) |
|---|---|---|---|
| [[Tan2026-Measuring]] | measures | ai_include / human:pending | In this work, we present the first systematic study of prompt-injection attacks in a widely used application: LLM-based resume screening. |
| [[Aminou2025-Ignore]] | measures | ai_include / human:pending | ~ In the context of resume screening, job candidates often exploit this technique to manipulate the applicant tracking system (ATS) by inserting a harmful prompt into the resume to be approved. |
| [[Ponce2026-Resumes]] | measures | ai_include / human:pending | This study examines how AI-assisted résumé screening responded to hidden instruction-like content (prompt injection) embedded within fictional résumés. |
<!-- literature:end -->
