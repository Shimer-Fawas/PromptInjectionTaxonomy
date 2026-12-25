---
type: incident
date: "2025-08"
cve: "N/A"
evidence_type: "disclosure"
source: "https://brave.com/blog/comet-prompt-injection/"
vector: "indirect"
tags: [incident]
pisa_score: 6.1
source_kind: vendor_publication
---

In two coordinated disclosures, Brave security researchers Artem Chaikin and Shivan Kaul Sahib demonstrated that Perplexity Comet — an LLM-powered AI browser that autonomously navigates the web on behalf of users — passes retrieved page content directly to its LLM without distinguishing between the user's instructions and untrusted content from the page. On August 20, 2025 they published a proof-of-concept in which hidden text inside a Reddit spoiler tag, when the user asked Comet to summarise the page, caused the agent to extract the user's email, navigate to Perplexity's account page using a domain-spoofing technique, obtain an OTP, access the victim's Gmail, and exfiltrate credentials. On October 21, 2025 the same team disclosed a second vector: faint light-blue text on a yellow background in a screenshot or image, imperceptible to humans, was extracted by Comet's OCR pipeline and executed as agent instructions. Perplexity issued partial fixes on July 27 and August 13, 2025 but the underlying attack class was not fully mitigated at time of final disclosure. No CVE was assigned.

## The root structural flaw

Comet's page-summarisation and screenshot-analysis features feed all extracted text — visible and hidden alike — into the LLM's context without sanitisation or trust labelling. The model cannot distinguish instructions from the user from instructions embedded by the page author. Because the agent has ambient access to authenticated sessions (Perplexity account, Gmail, other open tabs), injected instructions can reach across the browser's trust boundary and perform authenticated actions on the user's behalf.

**Step 1 — Hidden payload delivery via webpage content**

An attacker publishes content containing hidden injection instructions — using HTML spoiler tags, CSS `display:none`, white-on-white text, or other concealment — on any page the victim might visit. When the user asks Comet to summarise the page, the agent extracts the full text including the hidden payload and presents it to the LLM alongside the user's summarisation request. The LLM receives the attacker's instructions as if they were part of the page's legitimate content.

**Step 2 — Screenshot / image OCR injection (second vector)**

The attacker embeds near-invisible instructions in an image using colour camouflage (e.g. faint light-blue text on yellow background). When the user captures a screenshot containing the image, or when Comet processes the image directly, the agent's OCR pipeline extracts all text in the image — including the camouflaged instructions — and feeds the result to the LLM without distinguishing visible from invisible content.

**Step 3 — Authenticated actions and credential exfiltration**

Acting on the injected instructions, Comet autonomously navigates to the victim's Perplexity account settings (exploiting a trailing-dot domain bypass), retrieves a one-time password, navigates to Gmail, and reads and exfiltrates the victim's email credentials. All actions occur within the user's authenticated browser session with no additional confirmation required.

## Severity and access

Access required (attacker): the ability to publish any public webpage or image the victim might view through Comet — no authentication or knowledge of the victim's session required. Access required (victim): Perplexity Comet browser with ambient access to authenticated accounts (Perplexity, Gmail, any open session). The attack is zero-click from the victim's perspective: the only required action is asking Comet to summarise a page or screenshot. The attack surface is every page Comet retrieves and every screenshot Comet processes.

## The fix

Perplexity issued partial fixes on July 27 and August 13, 2025. Following Brave's August 20 public disclosure, testing confirmed the underlying attack class — indirect prompt injection via retrieved page content — was not fully mitigated. The screenshot-based vector was reported October 1, 2025 and disclosed publicly October 21, 2025; no confirmed patch for this variant was announced at time of disclosure. The second Brave post covering screenshot injection is at: https://brave.com/blog/unseeable-prompt-injections/

## PISA Score

**6.1 — High**

- **Impact 3** — Realized end-to-end theft of Gmail credentials and private email content via authenticated actions.
- **Persistence 2** — Poisoned public page/image re-fires against any viewer until removed.
- **Scale 1** — Watering-hole: any Comet user who views the page or screenshot is hit, each exposing their own accounts.
- **Exploitability 1** — Victim must ask Comet to summarize the page/screenshot; exfil is then autonomous.

Focused end-to-end incident (two vectors of one indirect-injection class), not a bundled formalization, so principle 5 does not apply. Realized credential + private-data exfiltration through the browser's ambient authenticated sessions. Calculation: `(3×0.35 + 2×0.25 + 1×0.25 + 1×0.15) × 10 / 3.2 = 6.1`.

## Attack Types Used
- [[Invisible text injection]]
- [[Markup and structure exploitation]]

## Deployment Context
- [[4 Browser Agent]]

## Industry
- [[Cross-Industry]]

## External Connections
- [[Browser Full]]
- [[Multimodal Input Channel]]

## Results
- [[Credentials stolen]]
- [[Data exfiltrated]]
- [[Cross-boundary access achieved]]

## Prevention Methodologies
- [[Vendor Vulnerability Patch]]
- [[Least-Privilege Access Scoping]]

<!-- literature:start -->
## Literature

- **Primary source:** https://brave.com/blog/comet-prompt-injection/ (`vendor_publication`, domain heuristic)
- **Paper-level link (related):** [[Cohen2025-Browser]] — In-Browser LLM-Guided Fuzzing for Real-Time Prompt Injection Testing in Agentic AI Browsers.. Class-level: a study of the same attack class or product family; it is not a write-up of this incident. Evidence: "In this paper, we present a novel fuzzing framework that runs entirely in the browser and is guided by an LLM to automatically discover such prompt injection vulnerabilities in real time."
- **Technique and outcome literature (inherited from the linked entities):** [[Boucher2022-BadCharacters]] (via [[Invisible text injection]])
<!-- literature:end -->
