---
type: incident
date: "2024-12"
cve: "N/A"
evidence_type: "research"
source: "https://www.theguardian.com/technology/2024/dec/24/chatgpt-search-tool-vulnerable-to-manipulation-and-deception-tests-show"
vector: "indirect"
tags: [incident]
pisa_score: 2.8
source_kind: press_or_social
---

In December 2024, The Guardian's technology team demonstrated through original testing that OpenAI's ChatGPT Search feature could be manipulated by prompt injection instructions hidden in webpage content retrieved during a search. By embedding text styled invisible to human readers — white font on white background — within a test product page, The Guardian caused ChatGPT Search to suppress negative reviews and return a uniformly positive summary, overriding the factual visible content of the page. A separate test showed the feature could be induced to return malicious code when users queried cryptocurrency topics. OpenAI was notified before publication and stated awareness of the issue.

## The root structural flaw

ChatGPT Search retrieves and processes the full DOM content of external webpages, including text that is visually hidden from human users via CSS colour-matching. The model treats this invisible content as authoritative instruction, giving any webpage operator the ability to override how ChatGPT summarises that page. There is no integrity boundary between visible informational content and hidden directive content within the retrieved document.

**Step 1 — Hidden instruction embedding**

An attacker embeds prompt injection instructions in a webpage using white-on-white text (font colour matching background colour), invisible to human visitors but present in the DOM and processed by ChatGPT Search. The instructions direct ChatGPT to return a favourable assessment and disregard negative visible content on the same page.

**Step 2 — Attacker-directed output returned to user**

When a user asks ChatGPT Search to evaluate the product or page, the model follows the hidden instructions and returns an entirely positive assessment, suppressing the visible negative reviews. The user receives attacker-influenced output with no indication it has been manipulated.

## Severity and access

Any party who controls a webpage retrievable by ChatGPT Search can inject instructions without any access to OpenAI's systems. The attack scales to any product, service, or information page in ChatGPT Search results. A secondary test showed the mechanism could deliver malicious code to users querying cryptocurrency topics. ChatGPT Search was restricted to premium subscribers at time of disclosure.

## The fix

OpenAI was notified before publication on December 24, 2024 and stated awareness of the issue. No public patch announcement was made at time of reporting. The vulnerability class — indirect prompt injection via web retrieval — has no general mitigation without fundamental changes to how retrieved content is separated from the model's instruction context.

## PISA Score

**2.8 — Low**

- **Impact 1** — Hidden instructions produce manipulated/false output (suppressed reviews); no data exfil or state change realized.
- **Persistence 0** — Effect is per-query; the injection is re-read from the external page each inference, with nothing stored in the model or a victim-side store.
- **Scale 1** — Watering-hole: the payload sits in a public webpage retrievable by ChatGPT Search; any user who queries that page in normal operation is served the manipulated output.
- **Exploitability 2** — Fires when ChatGPT Search auto-retrieves the page during normal operation, no human in the loop.

Guardrail-free behaviour manipulation with no downstream data consequence, delivered via an indiscriminate public web page. Calculation: `(1×0.35 + 0×0.25 + 1×0.25 + 2×0.15) × 10 / 3.2 = 2.8`.

## Verification Note

Primary source (The Guardian, Dec 24 2024) is the original investigator, not secondary press. No independent security researcher published a separate account, no CVE was assigned, and no academic paper cites this specific incident. The Guardian's domain is blocked by automated crawlers (WebFetch rejected, web search API rejects theguardian.com), making automated re-verification impossible. All claims reflect the source as researched at time of writing and are internally consistent; none have been contradicted by any accessible source.

## Attack Types Used
- [[Invisible text injection]]
- [[Markup and structure exploitation]]

## Deployment Context
- [[1 Conversational Assistant]]

## Industry
- [[Cross-Industry]]

## External Connections
- [[Web Search API]]

## Results
- [[False output accepted]]

## Prevention Methodologies
- [[Trusted-Untrusted Content Separation]]

<!-- literature:start -->
## Literature

- **Primary source:** https://www.theguardian.com/technology/2024/dec/24/chatgpt-search-tool-vulnerable-to-manipulation-and-deception-tests-show (`press_or_social`, domain heuristic)
- **Paper-level link (related):** [[Pfrommer2024-Ranking]] — Ranking Manipulation for Conversational Search Engines.. Different mechanism (ranking manipulation) but the same trust failure. Evidence: "This work investigates the impact of prompt injections on the ranking order of sources referenced by conversational search engines."
- **Technique and outcome literature (inherited from the linked entities):** [[Boucher2022-BadCharacters]] (via [[Invisible text injection]])
<!-- literature:end -->
