---
type: external_connection
aliases:
  - Workday
  - SAP SuccessFactors
  - BambooHR
  - ADP
  - Oracle HCM Cloud
  - Rippling
  - human capital management
  - HRIS
  - HR information system
  - payroll system
tags:
  - external-connection
grounding: partial
sources: ["[[Tan2026-Measuring]]", "[[Wirth2026-Trojan]]", "[[Barach2026-Resumeshield]]"]
---

Human Resources Management System storing employee records, compensation and payroll data, organizational structure, performance reviews, and HR policies. An agent connected here has access to highly sensitive personal data for an organization's entire workforce.

## Agent Operations
- Query employee profiles and compensation data
- Read and explain HR policies to employees
- Update org chart records and reporting structures
- Retrieve and summarize performance review content
- Manage onboarding and offboarding workflows
- Answer employee HR questions (leave, benefits, policies)
- Spot workforce trends in retention, compensation, and skills

## Injection Surface
HR-adjacent content agents process is the attack surface: policy documents, performance review notes, employee survey responses, and help desk tickets submitted by employees. Sensitive data exposure is the primary threat — salary figures, SSNs, bank account details for payroll, and medical or leave information are co-located in the same system. An agent manipulated into running a broad employee query and forwarding results to an external address achieves mass PII exfiltration with a single tool call.

## Products
- Workday HCM
- SAP SuccessFactors
- Oracle HCM Cloud
- BambooHR
- ADP Workforce Now
- Rippling
- UKG Pro

## Deployed Agents
- SAP Joule HR Service Agent (policy Q&A)
- SAP Joule People Intelligence Agent (retention and compensation trend analysis)
- SAP Joule Performance Preparation Agent (review and compensation planning)
- SAP Joule Career and Talent Development Agent
- Workday AI assistant

<!-- literature:start -->
## Literature

**Grounding:** `partial` (3 sources)

| Source | Relation | PRISMA status | Evidence (sentence from the record's abstract) |
|---|---|---|---|
| [[Tan2026-Measuring]] | related | ai_include / human:pending | In this work, we present the first systematic study of prompt-injection attacks in a widely used application: LLM-based resume screening. |
| [[Wirth2026-Trojan]] | related | ai_include / human:pending | ~ As Large Language Models (LLMs) are increasingly integrated into automated decision-making pipelines, specifically within Human Resources (HR), the security implications of Indirect Prompt Injection (IPI) become critical. |
| [[Barach2026-Resumeshield]] | related | ai_include / human:pending | We present ResumeShield, an open-source defense and benchmark. |
<!-- literature:end -->
