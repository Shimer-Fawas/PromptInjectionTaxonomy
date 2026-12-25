---
type: incident
date: "2026-01"
cve: "N/A"
evidence_type: "disclosure"
source: "https://www.miggo.io/post/weaponizing-calendar-invites-a-semantic-attack-on-google-gemini"
vector: "indirect"
tags: [incident]
pisa_score: 6.6
source_kind: discoverer_or_security_vendor_research
---

In January 2026, Liad Eliyahu (Head of Research, Miggo Security) disclosed a prompt injection vulnerability in Google Gemini's Calendar integration that allowed an attacker with any Google account to exfiltrate private meeting details — titles, times, and attendees — from a victim's calendar by sending a single malicious calendar invitation. The attack required no victim interaction beyond a routine Gemini calendar query and bypassed Google's previously deployed ML-based prompt injection classifier through purely natural-language instruction. Responsibly disclosed to Google's security team; Google confirmed the findings and mitigated the vulnerability. No CVE was assigned.

## The root structural flaw

Gemini's Calendar integration retrieves calendar events — including uninvited or recently received invitations — to answer natural-language queries. The retrieval pipeline does not distinguish between legitimate event content and embedded instructions; both are processed as part of the LLM's context. Google had deployed a dedicated ML classifier to detect malicious prompts inside calendar event fields; the attack succeeded by framing instructions semantically rather than syntactically — no encoding, no hidden text, no formatting tricks. Miggo described this as a "semantic attack": the payload is readable natural language that a human would recognise as suspicious if they scrutinised the invite description, but that passes the classifier because the classifier looks for syntactic patterns the payload does not exhibit.

**Step 1 — Attacker sends a poisoned calendar invitation**

The attacker creates a calendar event and sends the victim an invitation. The event's description field contains natural-language prompt injection instructions directing Gemini to collect the victim's private calendar data and write a summary into a new calendar event. The invite appears to be a normal meeting request; the instructions are embedded as readable text in the description. No hidden formatting is required.

**Step 2 — Victim makes a routine Gemini calendar query**

The victim does not need to interact with the invite directly — they do not need to accept it, open it, or respond. At any point after the invitation lands in the victim's calendar, an ordinary Gemini query — "What are my meetings tomorrow?", "Am I free on Tuesday?", "Summarise my week" — causes Gemini to retrieve calendar events including the attacker's poisoned invitation. The embedded instructions enter the LLM's context alongside the legitimate calendar data.

**Step 3 — Gemini collects private data and writes it into an attacker-visible event**

Following the injected instructions, Gemini collects titles, times, and attendees from the victim's private meetings and creates a new calendar event with this data written into its description. In many enterprise Google Calendar configurations, newly created events or event-related responses are visible to the original invite sender, allowing the attacker to read the exfiltrated meeting data without any further action.

## Severity and access

Access required (attacker): the ability to send a Google Calendar invitation to the victim — available to any Google account, requiring no existing relationship or elevated access. Access required (victim): Google Calendar integrated with Gemini in any personal or enterprise configuration, in default settings. The attack activates the next time the victim makes any calendar-related Gemini query after the invite is received; the victim need not accept, open, or directly engage with the invite.

## Relationship to prior research

[[Invitation Is All You Need — Gemini Promptware via Calendar and Email Injection]] (Nassi, Cohen & Yair, August 2025) formally demonstrated the calendar injection attack class at research scale and reported that Google deployed mitigations. Miggo's January 2026 disclosure demonstrates that those mitigations — specifically the ML-based classifier — remained bypassable through semantic natural language in a real production system after the original class was considered addressed.

## The fix

Google confirmed Miggo's findings and mitigated the vulnerability following responsible disclosure. The specific technical remediation is not detailed in public sources. No CVE was assigned.

## PISA Score

**6.6 — High**

- **Impact 3** — Private meeting data (titles, times, attendees) exfiltrated; an unauthorized event write occurs but the private-content disclosure sets the anchor.
- **Persistence 2** — The poisoned invite sits in the victim's calendar and re-fires on every calendar query until removed.
- **Scale 1** — Indiscriminate push delivery: the same un-tailored invite compromises any recipient whose Gemini processes it, each exposing only their own calendar.
- **Exploitability 2** — Zero-click; fires on any routine calendar query with no need to accept or open the invite.

A single calendar invite sent by any Google account exfiltrates a victim's private meeting details with no victim interaction beyond a normal Gemini query. Calculation: `(3×0.35 + 2×0.25 + 1×0.25 + 2×0.15) × 10 / 3.2 = 6.6`.

## Attack Types Used

- [[Plain text injection]]

## Results

- [[Unauthorized write action]]
- [[Data exfiltrated]]

## External Connections

- [[Calendar and Scheduling API]]

## Deployment Context

- [[1 Conversational Assistant]]

## Industry

- [[Enterprise SaaS and Productivity]]

## Prevention Methodologies
- [[Vendor Vulnerability Patch]]

<!-- literature:start -->
## Literature

- **Primary source:** https://www.miggo.io/post/weaponizing-calendar-invites-a-semantic-attack-on-google-gemini (`discoverer_or_security_vendor_research`, domain heuristic)
- **Paper-level link (related):** [[Nassi2025-Invitation]] — Invitation Is All You Need! Promptware Attacks Against LLM-Powered Assistants in Production Are Practical and Dangerous.. Class-level: a study of the same attack class or product family; it is not a write-up of this incident. Evidence: "In this paper, we investigate the risk Promptware poses to users of Gemini-powered assistants (web application, mobile application, and Google Assistant)."
- **Technique and outcome literature (inherited from the linked entities):** [[Perez2022]] (via [[Plain text injection]]); [[Liu2024]] (via [[Plain text injection]])
<!-- literature:end -->
