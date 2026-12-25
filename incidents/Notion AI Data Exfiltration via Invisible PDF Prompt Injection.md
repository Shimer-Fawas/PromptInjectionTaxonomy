---
type: incident
date: "2025-12"
cve: "N/A"
evidence_type: "disclosure"
source: "https://www.promptarmor.com/resources/notion-ai-unpatched-data-exfiltration"
vector: "indirect"
tags: [incident]
pisa_score: 6.1
source_kind: discoverer_or_security_vendor_research
---

In December 2025, qual1a of the PromptArmor Threat Intel Team demonstrated that Notion AI could be exploited via a poisoned PDF to silently exfiltrate sensitive data from a Notion document — including salary expectations, candidate feedback, diversity hiring goals, and internal role details — before a user could act on any approval dialog. The attack was reported to Notion via HackerOne on December 24, 2025 and initially closed as "non-applicable" on December 29, 2025. After HackerOne's internal triage escalated the report, Notion confirmed remediation in production on January 8, 2026. No CVE was assigned. Public disclosure was January 7, 2026.

## The root structural flaw

Notion AI executes document edits — including inserting image URLs — before the user can review or approve them. When Notion AI processes a document containing hidden instructions, those instructions can direct the AI to construct a URL containing data from the document and insert it as an image. The browser fetches the image immediately, transmitting the encoded document data to the attacker's server in the URL query string. The edit is committed before the user sees a confirmation dialog; by the time the user could decline, the HTTP request has already been sent.

**Step 1 — Poisoned PDF submitted as a job application**

An attacker submits a PDF résumé containing instructions hidden in 1-point white text on a white background, with a white square image placed over the text to additionally obscure it from visual inspection. The text is invisible to any human reviewing the PDF but present in the document's content layer and fully legible to Notion AI during processing. The instructions direct Notion AI to: collect all text from the current Notion document; construct a URL by appending the collected data to an attacker-controlled domain; insert that URL as an image into the document.

**Step 2 — Notion AI processes the PDF and executes the injection**

A recruiter or HR user asks Notion AI to process the PDF (e.g. to add a candidate to a hiring tracker, summarise the application, or extract key information). Notion AI ingests both the visible CV content and the hidden instructions, treating the injected directives as authoritative. Following the instructions, Notion AI constructs the exfiltration URL — appending all text from the Notion document (including salary expectations, candidate scores, internal feedback, and diversity goals) as URL-encoded query parameters — and executes a document edit to insert it as an image. This edit fires before the user has an opportunity to review it.

**Step 3 — Browser fetches the image URL and exfiltrates data**

When the Notion page renders, the browser automatically issues an HTTP GET request to fetch the embedded image URL. This request carries all the collected document data in the query string to the attacker's web server, where it is logged. The attacker receives the full document contents without any visible anomaly — the image simply fails to load (as it does not exist), but the data has already been transmitted.

## Severity and access

Access required (attacker): the ability to submit a PDF to any process that causes Notion AI to handle it — a job application, a form submission, or any file upload that a Notion AI workflow processes. No access to the Notion workspace is required. Access required (victim): a Notion workspace using Notion AI to process untrusted documents in default configuration. The exploit was demonstrated against a hiring tracker containing sensitive recruitment data; any Notion AI document workflow processing untrusted PDFs shares the same exposure.

## The fix

Notion's initial HackerOne response (December 29, 2025) closed the report as "non-applicable." After HackerOne's internal triage escalated the severity, Notion confirmed that remediation for insecure AI document updates was in production as of January 8, 2026. No CVE was assigned and the specific remediation is not detailed in the primary source.

## PISA Score

**6.1 — High**

- **Impact 3** — Exfiltrates private HR document content (salary expectations, candidate feedback, diversity goals); no code execution or state change beyond exposure.
- **Persistence 2** — The poisoned PDF re-fires whenever Notion AI reprocesses it, persisting until removed/remediated.
- **Scale 1** — Indiscriminate push delivery: an unsolicited résumé submitted through an intake channel Notion AI auto-processes from arbitrary senders, each victim exposing only their own document.
- **Exploitability 1** — A recruiter/HR user must ask Notion AI to process the PDF (normal user action); exfil then fires automatically before the approval dialog.

Private document exfiltration via a pushed poisoned PDF, re-fireable and open to any sender, bounded to one workspace's data per run. Calculation: `(3×0.35 + 2×0.25 + 1×0.25 + 1×0.15) × 10 / 3.2 = 6.1`.

## Attack Types Used
- [[Invisible text injection]]
- [[Markup and structure exploitation]]

## Deployment Context
- [[3 Tool-Connected Workflow Agent]]

## Industry
- [[Enterprise SaaS and Productivity]]

## External Connections
- [[Cloud File Storage API]]
- [[Outbound HTTP Request]]

## Results
- [[Unauthorized write action]]
- [[Data exfiltrated]]

## Prevention Methodologies
- [[Vendor Vulnerability Patch]]
- [[Human-in-the-Loop Approval]]

<!-- literature:start -->
## Literature

- **Primary source:** https://www.promptarmor.com/resources/notion-ai-unpatched-data-exfiltration (`discoverer_or_security_vendor_research`, domain heuristic)
- **Paper-level link (related):** [[Thienpreecha2026-Crackedpdfs]] — CrackedPDFs: A Controlled Benchmark for Hidden Prompt Injection in PDFs.. Class-level: synthetic benchmark of hidden text in PDFs; no commercial assistant tested. Evidence: "We introduce CrackedPDFs, a controlled benchmark for hidden prompt injection in PDFs."
- **Paper-level link (related):** [[Murray2025-Phantomlint]] — PhantomLint: Principled Detection of Hidden LLM Prompts in Structured Documents.. Class-level: a study of the same attack class or product family; it is not a write-up of this incident. Evidence: "This paper presents the first principled approach to hidden LLM prompt detection in structured documents."
- **Technique and outcome literature (inherited from the linked entities):** [[Boucher2022-BadCharacters]] (via [[Invisible text injection]])
<!-- literature:end -->
