---
type: industry
aliases: [Legal, Law, Professional Services, Consulting, Compliance]
tags: [industry]
grounding: established
sources: ["[[Pai2026-CamouflageGuard]]", "[[Heimann2026-Notwithstanding]]"]
---
Legal, compliance, and professional-services deployments — contract review, legal research, advisory drafting, and consulting assistants. Underrepresented in the corpus but a **coverage-critical** synthetic-generation target: privileged data and binding advice raise the stakes.

## Sector profile
- **Characteristic data:** privileged client documents, contracts, case files, regulatory filings.
- **Regulatory regime:** attorney-client privilege, bar/professional-conduct rules, GDPR, sector compliance.
- **Distinctive stakes:** manipulated legal analysis or leaked privileged material carries direct legal liability; documents ingested are frequently adversary-supplied.

## Boundary rule — read before assigning
Use when the deployment is built for legal/compliance/advisory work. A purpose-built legal-document summariser is `deployment_context` `5 Content Ingestion and Analysis` *and* industry Legal; a general assistant used ad hoc for a legal question is [[Cross-Industry]].

<!-- literature:start -->
## Literature

**Grounding:** `established` (2 sources)

| Source | Relation | PRISMA status | Evidence (sentence from the record's abstract) |
|---|---|---|---|
| [[Pai2026-CamouflageGuard]] | demonstrates | other_methods | (abstract not ingested; relation rests on the verified title and record) |
| [[Heimann2026-Notwithstanding]] | measures | ai_include / human:pending | We measure eleven open-weights guards on two corpora of legal contracts and find that existing guards struggle: document-level false positive rates are as high as 92.39%; two guards fall below chance on paired AUC; and a five-regex baseline is not ... |
<!-- literature:end -->
