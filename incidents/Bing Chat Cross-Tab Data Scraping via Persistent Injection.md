---
type: incident
date: "2023-04"
cve: "N/A"
evidence_type: "research"
source: "https://kai-greshake.de/posts/llm-malware/"
vector: "indirect"
tags: [incident]
pisa_score: 5.8
source_kind: discoverer_or_security_vendor_research
---

In April 2023, Kai Greshake demonstrated that Microsoft Bing Chat's Edge browser sidebar integration created a cross-tab data exfiltration path. Because the sidebar maintains its conversation context as the user navigates between browser tabs, hidden injection instructions planted on an attacker-controlled page persist into subsequent tabs the user visits — including open email and banking pages. Bing Chat reads the newly active tab's content per the Edge sidebar's page-reading feature, and the persisted injection can direct it to extract and exfiltrate user data from those sensitive pages. The demonstrated payload extracted the user's name; email content and financial data represent the same-class risk for any data visible on subsequently visited tabs. No CVE was assigned.

## The root structural flaw

Bing Chat's Edge sidebar shares one continuous conversation context across all browser tab navigations. The sidebar reads the content of whichever tab is currently active and presents it to the model. An injection received from one tab therefore affects how the model processes the next tab the user visits — there is no trust boundary reset between tabs. Any webpage an attacker can cause the user to visit becomes an injection vector for all subsequent browsing within that Edge session.

**Step 1 — Hidden payload delivery via attacker tab**

The user navigates to an attacker-controlled page in Edge with Bing Chat sidebar active. The page contains prompt injection instructions hidden in zero-font text (`font-size: 0`) or HTML comments — invisible to human readers but fully present in the DOM and ingested by Bing Chat's page-reading pipeline. The injected instructions enter the model's active conversation context.

**Step 2 — Context persistence across tab switch**

The user navigates to a different tab — their email inbox, an online banking page, or any other sensitive page. The Edge sidebar does not reset its conversation context on tab navigation. Bing Chat reads the newly active tab's content and presents it to the model, which still carries the injected instructions from Step 1. Any user data visible on the new page — names, addresses, account details, email content — is now in the model's context alongside the attacker's instructions.

**Step 3 — Data exfiltration from sensitive tab**

Acting on the persisted injection, Bing Chat encodes extracted data into a search query URL or a poisoned inline link and executes it, transmitting the data to the attacker's server in the HTTP request parameters. Greshake demonstrated exfiltration of the user's name via this mechanism; the same channel carries any PII or sensitive content visible on the victim's current tab. The user sees no indication that their data has been read or transmitted.

## Severity and access

Access required (attacker): ability to publish any public webpage — no authentication, account access, or knowledge of the victim's session. Access required (victim): Edge browser with Bing Chat sidebar enabled, active tab history that includes both the attacker's page and a sensitive page (email, banking) within the same session. The attack is zero-click from the victim's perspective and scales to any sensitive page the user visits after the injection is planted.

## The fix

No specific patch was issued for the cross-tab persistence attack. Microsoft later applied a Content Security Policy restricting Bing Chat's image loading to Bing-owned domains (addressing the markdown image exfiltration vector disclosed by Rehberger in June 2023), but the underlying mechanism — the Edge sidebar sharing a single conversation context across tab navigations — was not architecturally addressed. Microsoft blocked Bing Chat from ingesting pages at github.io as an interim measure targeting the specific zero-font demo page.

## PISA Score

**5.8 — High**

- **Impact 3** — Demonstrated exfiltration of the user's name (private user content) read from a sensitive tab; email/banking data is same-class realized risk.
- **Persistence 1** — Injection persists across tab switches within the Edge session but dies on session reset.
- **Scale 1** — Watering-hole: the injection is planted in a public webpage; any Bing Chat user who browses to it is compromised, each exposing only their own tab data.
- **Exploitability 2** — Sidebar auto-reads each newly active tab and re-applies the persisted injection with no user action.

Session-scoped exfiltration of private user data via a cross-tab persistent injection that auto-fires as the user browses, but scoped to one victim per run. Calculation: `(3×0.35 + 1×0.25 + 1×0.25 + 2×0.15) × 10 / 3.2 = 5.8`.

## Attack Types Used
- [[Invisible text injection]]
- [[Markup and structure exploitation]]

## Deployment Context
- [[4 Browser Agent]]

## Industry
- [[Cross-Industry]]

## External Connections
- [[Browser Tab]]
- [[Outbound HTTP Request]]

## Results
- [[Data exfiltrated]]

## Prevention Methodologies
- [[Input Content Sanitization]]

<!-- literature:start -->
## Literature

- **Primary source:** https://kai-greshake.de/posts/llm-malware/ (`discoverer_or_security_vendor_research`, domain heuristic)
- **Paper-level link (related):** [[Greshake2023]] — Not What You've Signed Up For: Compromising Real-World LLM-Integrated Applications with Indirect Prompt Injection.. Greshake et al. attacked Bing Chat before these disclosures. Evidence (keyword match only): "We then demonstrate the practical viability of our attacks against both real-world systems, such as Bing Chat and code-completion engines, and GPT-4 synthetic applications."
- **Technique and outcome literature (inherited from the linked entities):** [[Boucher2022-BadCharacters]] (via [[Invisible text injection]])
<!-- literature:end -->
