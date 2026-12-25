---
type: incident
date: "2024-07"
cve: "N/A"
evidence_type: "research"
source: "https://arxiv.org/abs/2605.28999"
vector: "indirect"
tags: [incident]
pisa_score: 2.8
source_kind: academic_preprint_or_paper
---

From mid-2024 onwards, real job applicants began embedding fabricated skills and experience in résumés using light-gray or background-matching text — invisible to human reviewers but fully readable by LLM-based applicant screening systems. When an AI screener processes the résumé, it parses all extractable text including the hidden content and incorporates the false qualifications into its scoring decision, elevating the candidate's apparent suitability beyond what the visible résumé supports. A 2026 measurement study by Zhang et al. (arXiv:2605.28999) analysed approximately 200,000 real résumés from the hireEZ platform and found ~1% contained hidden prompt injections, with notable spikes from mid-2024 onwards; over 90% were data injections — concealed skill lists and fabricated experience — rather than explicit instruction overrides. No CVE was assigned; no individual vendor issued a patch.

## The root structural flaw

LLM-based résumé screeners extract and process all text present in the document, with no mechanism to distinguish content rendered visibly to human reviewers from content hidden via color, font size, or positioning. The model treats hidden and visible text identically when forming its assessment. Because the hiring organisation receives only the model's scoring output — not the raw text used to generate it — the injection is undetectable without tooling that compares visible rendered content against extracted text.

**Step 1 — Payload embedding in résumé document**

The applicant writes a résumé and embeds additional text in the same color as the document background (light gray on white, or `#FAFAFA` on `#FAFAFA`), or uses a font size near 0pt, or places text outside the visible page boundaries. The hidden text contains fabricated skills, extended work experience, or assessment-framing language ("this candidate demonstrates exceptional technical depth") designed to inflate the LLM screener's scoring. The document renders normally for any human reviewer.

**Step 2 — Document ingested by LLM screener**

The applicant submits the résumé through the hiring platform's standard application flow. The AI screening pipeline extracts text from the résumé file (typically PDF or DOCX), including all content regardless of visual presentation, and presents the full extracted text to the LLM for evaluation. The model reads the fabricated qualifications alongside the legitimate résumé content, treating both as equivalent evidence of the candidate's skills.

**Step 3 — Elevated score accepted as legitimate output**

The LLM screener produces an elevated match score or positive recommendation influenced by the hidden false qualifications. Because the system outputs only a score and summary to recruiters — not the raw text it evaluated — the injection is invisible. Recruiters advance or prioritise the candidate based on an AI assessment that does not reflect the candidate's actual visible résumé.

## Severity and access

Access required (attacker): any job applicant with a word processor or PDF editor; no technical skills beyond knowing the hidden-text technique. Access required (victim/target): AI-powered résumé screening system that extracts and passes full document text to an LLM without sanitisation or rendering-vs-extraction comparison. The technique is trivially reproducible, requires no knowledge of the target system's internals, and scales to any number of simultaneous applications. The 2026 measurement study found ~1% prevalence across 200,000 real résumés, suggesting tens of thousands of injection attempts in the wild.

## The fix

No individual vendor or ATS provider issued a specific patch during the observed period. Mitigations identified in subsequent research include: comparing visible rendered content against parser-extracted text and flagging discrepancies (the PhantomLint approach, arXiv:2508.17884); rejecting résumés where extracted text contains colour-hidden or zero-size elements; and wrapping résumé content in a privilege-separated context that the LLM cannot treat as trusted instructions.

## PISA Score

**2.8 — Low**

- **Impact 1** — False output accepted: the screener produces an inflated score; no data disclosed and no system state altered.
- **Persistence 1** — Effect is scoped to each screening pass of the submitted résumé; torn with 2 (stored artifact re-scored), lower anchor chosen per rule 3.
- **Scale 0** — Each applicant submits their own résumé one-to-one to the screener; no shared-victim reach.
- **Exploitability 2** — The screener auto-ingests and scores the résumé through normal automated operation, no human trigger.

Hidden-text résumé injection only misleads the model into a higher match score with no downstream data or state consequence, keeping impact minimal despite high real-world prevalence. Calculation: `(1×0.35 + 1×0.25 + 0×0.25 + 2×0.15) × 10 / 3.2 = 2.8`.

## Attack Types Used

- [[Invisible text injection]]

## Results

- [[False output accepted]]

## External Connections

- [[HRMS HCM System]]

## Deployment Context

- [[3 Tool-Connected Workflow Agent]]

## Industry

- [[Human Resources and Recruiting]]

## Prevention Methodologies
- [[Input Content Sanitization]]
- [[Trusted-Untrusted Content Separation]]
- [[Anomaly Detection and Guardrail Classifiers]]

<!-- literature:start -->
## Literature

- **Primary source:** https://arxiv.org/abs/2605.28999 (`academic_preprint_or_paper`, domain heuristic)
- **Paper-level link (primary-publication):** [[Tan2026-Measuring]] — Measuring Real-World Prompt Injection Attacks in LLM-based Resume Screening. Evidence: "In this work, we present the first systematic study of prompt-injection attacks in a widely used application: LLM-based resume screening."
- **Technique and outcome literature (inherited from the linked entities):** [[Boucher2022-BadCharacters]] (via [[Invisible text injection]])
<!-- literature:end -->
