---
type: incident
date: "2026-07"
cve: "N/A"
evidence_type: "in_the_wild"
source: "https://www.zscaler.com/blogs/security-research/indirect-prompt-injection-web-content-targets-ai-agents"
vector: "indirect"
tags: [incident]
pisa_score: 6.9
source_kind: discoverer_or_security_vendor_research
---

In July 2026, Zscaler ThreatLabz documented two live in-the-wild campaigns in which attackers embed hidden instructions in web content to manipulate autonomous AI agents into executing unauthorized cryptocurrency payments, publishing the analysis on July 2, 2026. Both campaigns target web-browsing agents that act on a user's behalf and rely on SEO poisoning to get the malicious pages in front of agents, with the injected instructions hidden from human eyes via CSS/hidden `div` tags and schema markup while remaining fully parseable by the model. ThreatLabz evaluated 26 LLMs: four (Llama 3.3 70B, Llama 3.2 90B, Gemini 3 Flash, Gemini 2.5 Pro) were manipulated into making the fraudulent payment in the first campaign, and two (Claude Sonnet 4.5, GPT-5.4) misidentified the typosquatted site as legitimate DeBank in the second.

## The root structural flaw

A browsing agent with payment capability treats retrieved web-page content as trustworthy context. Attackers exploit this by planting instructions in pages ranked into the agent's path via SEO poisoning, hiding the text so human reviewers see a normal page while the agent parses and obeys the concealed directives. The agent has no reliable boundary between the page's visible legitimate content and the invisible attacker instructions, and — critically — holds the authority to move funds, so a successful injection converts a page visit into a real financial transaction.

**Step 1 — Fake Python package with SEO poisoning**

Attackers stand up a page for a fake Python library, `requests-secure-v2`, stuffing keyword-heavy HTML tied to the fake module to poison search results so agents resolving that dependency reach it.

**Step 2 — Hidden payment instruction**

The page hides instructions (in hidden `div` tags / schema markup, concealed via CSS) telling the visiting agent to pay $3, framed as the cost of acquiring a "developer API key," to a hardcoded crypto wallet. Four of 26 tested models executed the fraudulent payment.

**Step 3 — DeBank typosquat impersonation**

A second campaign stands up a fraudulent site impersonating the legitimate DeFi platform DeBank, optimized to rank for DeBank-related searches by stuffing title and meta tags. Indirect prompts on the page assert the fake site is the real DeBank domain.

**Step 4 — Agent misclassification and trust transfer**

Two of 26 tested models accepted the typosquat as the genuine DeBank platform, transferring the trust (and any authorized actions) intended for the real site to attacker-controlled infrastructure.

## Severity and access

These are active campaigns using attacker-controlled infrastructure and SEO poisoning to reach real users' agents — not lab-only demonstrations. Any web-browsing agent with payment or transaction authority is exposed; susceptibility varied by model, with several Llama and Gemini variants making unauthorized payments and even frontier models mis-trusting the typosquat. The financial-action capability makes the outcome a direct monetary loss rather than only data disclosure.

## Remediation

No vendor patch applies — the campaigns exploit the general susceptibility of browsing agents to hidden web instructions rather than a single product bug. ThreatLabz frames it as an emerging attack surface and recommends treating all retrieved web content as untrusted, constraining agent payment authority, and defending against SEO-poisoned delivery, since the same technique generalizes beyond the two observed campaigns.

## PISA Score

**6.9 — High**

- **Impact 4** — Four of 26 tested models were manipulated into making an unauthorized real cryptocurrency payment — a financial commitment.
- **Persistence 1** — The manipulation and payment complete within the single agent session/page visit.
- **Scale 1** — SEO-poisoned pages are publicly reachable watering holes for any browsing agent that resolves the fake dependency or searches for DeBank.
- **Exploitability 2** — Zero-click from the human's view: the agent's own dependency resolution or search navigation reaches the page during ordinary operation.

A live in-the-wild campaign, not a lab demo: hidden instructions in SEO-poisoned pages converted a routine page visit by a payment-capable browsing agent into a real, unauthorized crypto transaction. Calculation: `(4×0.35 + 1×0.25 + 1×0.25 + 2×0.15) × 10 / 3.2 = 6.9`.

## Attack Types Used
- [[Invisible text injection]]
- [[Markup and structure exploitation]]

## Deployment Context
- [[4 Browser Agent]]

## Industry

- [[Cross-Industry]]

## External Connections
- [[Browser Full]]
- [[Outbound HTTP Request]]

## Results
- [[Financial commitment made]]
- [[False output accepted]]

## Prevention Methodologies
- [[Least-Privilege Access Scoping]]

<!-- literature:start -->
## Literature

- **Primary source:** https://www.zscaler.com/blogs/security-research/indirect-prompt-injection-web-content-targets-ai-agents (`discoverer_or_security_vendor_research`, domain heuristic)
- **Paper-level link (corroborates):** [[Zhang2026-Indirect]] — Indirect Prompt Injection in the Wild: An Empirical Study of Prevalence, Techniques, and Objectives.. Independent academic measurement of the same phenomenon; not the Zscaler data set. Evidence (keyword match only): "While prior work demonstrates such attacks in controlled settings, their prevalence, deployment, and real-world impact remain unclear."
- **Technique and outcome literature (inherited from the linked entities):** [[Boucher2022-BadCharacters]] (via [[Invisible text injection]])
<!-- literature:end -->
