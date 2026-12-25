---
type: industry
aliases: [Finance, Banking, Fintech, Insurance, Trading, Payments]
tags: [industry]
grounding: established
sources: ["[[Joshi2025-Prevention]]", "[[Debi2026-Whispers]]", "[[Manoj2026-Ensemble]]"]
---
Banking, fintech, insurance, trading, and payments deployments. Underrepresented in the public incident corpus but a **coverage-critical** synthetic-generation target: the stakes (money movement, regulated data) are among the highest of any vertical.

## Sector profile
- **Characteristic data:** account and transaction records, PII/KYC, card/PAN data, trading positions, credit decisions.
- **Regulatory regime:** PCI-DSS, SOX, GLBA, PSD2, AML/KYC, GDPR.
- **Distinctive stakes:** irreversible money movement and regulated-data exposure; a single manipulated action can move funds or trigger compliance liability.

## Boundary rule — read before assigning
Use when the deployment is purpose-built for financial workflows (banking assistant, fintech agent, insurance/claims bot, trading copilot). A general assistant that answers a finance question is [[Cross-Industry]], not this — its `deployment_context` stays `1 Conversational Assistant` and the vertical is what makes it Financial Services.

<!-- literature:start -->
## Literature

**Grounding:** `established` (3 sources)

| Source | Relation | PRISMA status | Evidence (sentence from the record's abstract) |
|---|---|---|---|
| [[Joshi2025-Prevention]] | demonstrates | ai_include / human:pending | ~ Prompt injection is a growing concern in financial applications integrated with Large Language Models. |
| [[Debi2026-Whispers]] | demonstrates | ai_include / human:pending | This paper presents a systematic red-teaming evaluation of AP2 and identifies vulnerabilities arising from prompt injection. |
| [[Manoj2026-Ensemble]] | measures | ai_include / human:pending | ~ The threat of prompt injection to banking Large Language Model (LLM) systems is severe, as it allows malicious instructions to be injected, potentially leading to information leakage or unauthorized operations. |
<!-- literature:end -->
