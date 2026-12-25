---
type: paper
citekey: EchoLeak
title: "EchoLeak: The First Real-World Zero-Click Prompt Injection Exploit in a Production LLM System"
authors: ["Pavan Reddy", "Aditya Sanjay Gujral"]
year: 2025
venue: "AAAI Fall Symposia"
doi: "10.1609/aaaiss.v7i1.36899"
arxiv: "2509.10540"
url: "https://doi.org/10.1609/AAAISS.V7I1.36899"
source_kind: academic
peer_reviewed_heuristic: true
prisma_route: database_search
prisma_record_no: 1453
prisma_ai_screen: include
prisma_human_decision: pending
in_references_bib: true
tags: [paper]
---
<!-- literature:start -->
**Reddy and Gujral 2025.** EchoLeak: The First Real-World Zero-Click Prompt Injection Exploit in a Production LLM System. AAAI Fall Symposia. arXiv:2509.10540. doi:10.1609/aaaiss.v7i1.36899

**PRISMA AI screen (include):** Case study of a zero-click prompt injection exploit.

## Abstract (from the PRISMA record)

Large language model (LLM) assistants are increasingly integrated into enterprise workflows, raising new security concerns as they bridge internal and external data sources. This paper presents an in-depth case study of EchoLeak (CVE-2025-32711), a zero-click prompt injection vulnerability in Microsoft 365 Copilot that enabled remote, unauthenticated data exfiltration via a single crafted email. By chaining multiple bypasses--evading Microsoft’s XPIA (Cross Prompt Injection Attempt) classifier, circumventing link redaction with reference-style Markdown, exploiting auto-fetched images, and abusing a Microsoft Teams proxy allowed by the content security policy, EchoLeak achieved full privilege escalation across LLM trust boundaries without user interaction. We analyze why existing defenses failed, and outline a set of engineering mitigations including prompt partitioning, enhanced input/output filtering, provenance-based access control, and strict content security policies. Beyond the specific exploit, we derive generalizable lessons for building secure AI copilots, emphasizing the principle of least privilege, defense-in-depth architectures, and continuous adversarial testing. Our findings establish prompt injection as a practical, high-severity vulnerability class in production AI systems and provide a blueprint for defending against future AI-native threats.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[Markup and structure exploitation]] | attack_type | demonstrates | ~ By chaining multiple bypasses--evading Microsoft’s XPIA (Cross Prompt Injection Attempt) classifier, circumventing link redaction with reference-style Markdown, exploiting auto-fetched images, and abusing a Microsoft Teams proxy allowed by the content ... |
| [[Cloud File Storage API]] | external_connection | related | — |
| [[Outbound HTTP Request]] | external_connection | demonstrates | This paper presents an in-depth case study of EchoLeak (CVE-2025-32711), a zero-click prompt injection vulnerability in Microsoft 365 Copilot that enabled remote, unauthenticated data exfiltration via a single crafted email. |
| [[EchoLeak — CVE-2025-32711]] | incident | primary-publication | This paper presents an in-depth case study of EchoLeak (CVE-2025-32711), a zero-click prompt injection vulnerability in Microsoft 365 Copilot that enabled remote, unauthenticated data exfiltration via a single crafted email. |
| [[GeminiJack — Google Gemini Enterprise Zero-Click Data Exfiltration via Workspace Injection]] | incident | related | This paper presents an in-depth case study of EchoLeak (CVE-2025-32711), a zero-click prompt injection vulnerability in Microsoft 365 Copilot that enabled remote, unauthenticated data exfiltration via a single crafted email. |
| [[Reprompt — Microsoft Copilot Personal Data Exfiltration — CVE-2026-24307]] | incident | related | This paper presents an in-depth case study of EchoLeak (CVE-2025-32711), a zero-click prompt injection vulnerability in Microsoft 365 Copilot that enabled remote, unauthenticated data exfiltration via a single crafted email. |
| [[ShareLeak — Microsoft Copilot Studio SharePoint-to-Outlook Exfiltration — CVE-2026-21520]] | incident | related | This paper presents an in-depth case study of EchoLeak (CVE-2025-32711), a zero-click prompt injection vulnerability in Microsoft 365 Copilot that enabled remote, unauthenticated data exfiltration via a single crafted email. |
| [[Enterprise SaaS and Productivity]] | industry | demonstrates | This paper presents an in-depth case study of EchoLeak (CVE-2025-32711), a zero-click prompt injection vulnerability in Microsoft 365 Copilot that enabled remote, unauthenticated data exfiltration via a single crafted email. |
| [[Egress Domain Allowlisting]] | prevention_methodology | related | We analyze why existing defenses failed, and outline a set of engineering mitigations including prompt partitioning, enhanced input/output filtering, provenance-based access control, and strict content security policies. |
| [[Output Sanitization and Escaping]] | prevention_methodology | related | ~ By chaining multiple bypasses--evading Microsoft’s XPIA (Cross Prompt Injection Attempt) classifier, circumventing link redaction with reference-style Markdown, exploiting auto-fetched images, and abusing a Microsoft Teams proxy allowed by the content ... |
| [[Passive Content Rendering Restriction]] | prevention_methodology | related | ~ By chaining multiple bypasses--evading Microsoft’s XPIA (Cross Prompt Injection Attempt) classifier, circumventing link redaction with reference-style Markdown, exploiting auto-fetched images, and abusing a Microsoft Teams proxy allowed by the content ... |
| [[Data exfiltrated]] | result | demonstrates | This paper presents an in-depth case study of EchoLeak (CVE-2025-32711), a zero-click prompt injection vulnerability in Microsoft 365 Copilot that enabled remote, unauthenticated data exfiltration via a single crafted email. |
<!-- literature:end -->

<!-- user-notes -->
## Notes
