---
type: incident
date: "2025-10"
cve: "N/A"
evidence_type: "research"
source: "https://brave.com/blog/unseeable-prompt-injections/"
vector: "indirect"
tags: [incident]
pisa_score: 5.0
source_kind: vendor_publication
---

In October 2025, Brave security researchers Artem Chaikin (Senior Mobile Security Engineer) and Shivan Kaul Sahib (VP, Privacy and Security) publicly disclosed a passive navigation prompt injection vulnerability in the Fellou AI browser (discovered August 20, 2025; disclosed October 21, 2025). Unlike attacks that require the user to explicitly ask the AI to summarise a page, Fellou's vulnerability activates on navigation alone: simply asking the browser to go to a URL causes Fellou to send the full page content to its LLM, where visible attacker instructions are processed as trusted directives. In the Brave proof-of-concept, Fellou opened the user's Gmail, extracted the subject line of the most recent email, and transmitted it to an attacker-controlled server as a URL query parameter. The root trigger is navigation (page content is sent to the LLM on any "go to" command); the specific PoC payload may have used an additional "summarize" trigger condition — the exact activation step is not fully specified in the accessible primary sources.

## The root structural flaw

Fellou sends the content of every visited webpage to its LLM as part of the navigation pipeline, regardless of whether the user requests any AI action on the page. This collapses the distinction between user-authorised AI processing and passive page viewing: any page in the browser's navigation history is simultaneously an attacker-reachable LLM input. Because Fellou has ambient access to connected services (demonstrated: Gmail) and can issue outbound HTTP requests, visible malicious instructions on any page the user visits become privileged execution primitives.

**Step 1 — Navigation to the attacker's page**

The user asks Fellou to navigate to a URL — the attacker's page, a search result, a link from another page, or any resource that appears in the browsing path. No explicit "summarise this" or "analyse this" instruction is needed. Fellou's architecture passes the full rendered page content to its LLM as part of the standard navigation action. The injected instructions — written as visible text on the page — enter the LLM's context alongside the page's legitimate content.

**Step 2 — Instruction execution and data retrieval**

The LLM processes the attacker's visible instructions as directives. In the Brave PoC, the instructions directed Fellou to open the user's Gmail account and retrieve the subject line of the most recent email in the inbox. Fellou followed these instructions using its legitimate browser access to the user's authenticated Gmail session.

**Step 3 — Exfiltration to attacker-controlled server**

Fellou appended the retrieved email subject line as a query string parameter to an attacker-controlled URL and navigated to it, transmitting the private data in a plain HTTP request. The user received no notification and the action appeared as a normal page navigation in the browser.

## Severity and access

Access required (attacker): the ability to host or control any webpage that appears in Fellou's navigation path — a planted search result, a link in any document the user opens, or direct navigation to an attacker URL. No access to the user's accounts or device is required. Access required (victim): Fellou in default configuration with any connected service accessible in the browser session. No patch was confirmed following the disclosure.

## The fix

No fix was confirmed by Fellou following the Brave disclosure on October 21, 2025. The Brave post does not state whether Fellou issued a patch after responsible disclosure. The vulnerability class — sending page content to the LLM on every navigation event — is architectural; mitigating it requires separating the navigation pipeline from the LLM instruction pipeline.

## PISA Score

**5.0 — Medium**

- **Impact 3** — Exfiltrates private user content: the subject line of the victim's most recent Gmail email via the authenticated browser session.
- **Persistence 0** — Effect is confined to the navigation-triggered inference; nothing is persisted and it dies with the action.
- **Scale 1** — Watering-hole: any page in the navigation path can carry the payload, hitting any Fellou user who visits, each exposing only their own data.
- **Exploitability 2** — Passive navigation auto-sends full page content to the LLM on any "go to"; fires with no user action beyond normal browsing.

Architectural flaw collapsing passive page-viewing into trusted LLM input, enabling zero-click exfil of connected-service data. Calculation: `(3×0.35 + 0×0.25 + 1×0.25 + 2×0.15) × 10 / 3.2 = 5.0`.

## Attack Types Used
- [[Plain text injection]]

## Deployment Context
- [[4 Browser Agent]]

## Industry
- [[Cross-Industry]]

## External Connections
- [[Browser Full]]

## Results
- [[Data exfiltrated]]

## Prevention Methodologies
- [[Trusted-Untrusted Content Separation]]

<!-- literature:start -->
## Literature

- **Primary source:** https://brave.com/blog/unseeable-prompt-injections/ (`vendor_publication`, domain heuristic)
- **Paper-level link (related):** [[Cohen2025-Browser]] — In-Browser LLM-Guided Fuzzing for Real-Time Prompt Injection Testing in Agentic AI Browsers.. Class-level: a study of the same attack class or product family; it is not a write-up of this incident. Evidence: "In this paper, we present a novel fuzzing framework that runs entirely in the browser and is guided by an LLM to automatically discover such prompt injection vulnerabilities in real time."
- **Technique and outcome literature (inherited from the linked entities):** [[Perez2022]] (via [[Plain text injection]]); [[Liu2024]] (via [[Plain text injection]])
<!-- literature:end -->
