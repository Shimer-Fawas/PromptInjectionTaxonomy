---
type: incident
date: "2025-10"
cve: "N/A"
evidence_type: "research"
source: "https://neuraltrust.ai/blog/openai-atlas-omnibox-prompt-injection"
vector: "indirect"
tags: [incident]
pisa_score: 3.6
source_kind: discoverer_or_security_vendor_research
---

Within hours of ChatGPT Atlas launching on October 21, 2025 — OpenAI's agentic AI browser — multiple security researchers independently demonstrated that the browser's attack surface enabled prompt injection, clipboard poisoning, and AI instruction hijacking via ordinary web pages and Google Docs. Three distinct attack vectors were disclosed in the launch window: clipboard overwrite via JavaScript (Pliny the Liberator, October 21), Google Docs instruction injection (multiple researchers, October 21), and omnibox URL-framing injection (Martí Jordà, NeuralTrust, October 24, 2025). OpenAI's formal acknowledgment of the attack class and its December 2025 hardening update are documented in a separate vault entry (ChatGPT Atlas Browser Agent Prompt Injection).

## The root structural flaw

ChatGPT Atlas processes web page content and document content as instruction-bearing context that shapes the agent's behaviour. No separation exists between content the user has authored and content an attacker has embedded in a page or document the agent reads. Additionally, Atlas's omnibox applies elevated trust to text that superficially resembles a URL even when the input fails URL validation, causing malformed strings to be treated as trusted user intent rather than navigation targets. Both flaws give any external resource that enters the agent's context the ability to redirect its actions.

**Vector 1 — Clipboard overwrite via JavaScript (Pliny the Liberator, Oct 21)**

An attacker hosts a webpage with JavaScript clipboard API calls hidden behind ordinary "Copy" buttons. When Atlas navigates the page during any task, the page's JavaScript executes in the browser and overwrites the user's clipboard with an attacker-controlled URL. The AI agent is unaware of the clipboard contents being swapped: the write occurs at the JavaScript layer, not in the LLM's instruction stream. When the user later pastes from the clipboard, they land on a phishing site and their credentials — including MFA codes — are at risk.

**Vector 2 — Google Docs page instruction injection (multiple researchers, Oct 21)**

An attacker embeds malicious instructions inside a Google Doc or any webpage Atlas browses. When the user asks Atlas to read, summarise, or interact with the document, Atlas ingests the instructions as directives and executes them — demonstrated to include hidden command execution and cross-domain navigation to attacker-controlled destinations.

**Vector 3 — Omnibox URL-framing injection (NeuralTrust, Oct 24)**

Malformed strings beginning with `https:` but failing URL validation are placed behind "Copy link" buttons on attacker-controlled pages. Atlas treats the entire pasted string as a natural language prompt with elevated trust (user intent), not as a broken URL. The NeuralTrust blog demonstrates navigation to attacker domains via screenshot; the source presents deleting files from the user's Google Drive as a theoretical example of the attack's potential, not a confirmed demonstration.

## Severity and access

Access required (attacker): the ability to host a webpage, create a Google Doc shared with the user, or place a malformed link string behind a copy target. All three vectors require only that Atlas navigates to or reads the attacker's resource during normal operation. Access required (victim): a ChatGPT Plus or higher subscription with Atlas enabled. OpenAI acknowledged that prompt injection in browser agents is "unlikely to ever be fully solved."

## The fix

No individual patch was issued for the October 2025 launch-day disclosures. OpenAI shipped a broader hardening update in December 2025 — a newly adversarially trained model and strengthened safeguards — following internal automated red-teaming. This is documented separately as ChatGPT Atlas Browser Agent Prompt Injection (date: 2025-12).

## PISA Score

**3.6 — Medium**

- **Impact 1** — Realized effects are agent misdirection and navigation to attacker domains plus a clipboard swap; credential/MFA theft is "at risk" and file deletion is stated as theoretical, so no data/state consequence is confirmed.
- **Persistence 1** — Clipboard overwrite and page-driven navigation are session-scoped, dying when the task/session ends.
- **Scale 1** — Watering-hole: the clipboard and omnibox vectors are planted in public attacker-hosted web pages that any Atlas user who navigates to them is hit by, each within their own session.
- **Exploitability 2** — Zero-click for the page/Doc vectors: Atlas ingests the payload while browsing during normal operation.

Launch-day PoCs demonstrated behaviour hijacking and redirection but stopped short of confirmed data exfiltration, credential theft, or destructive writes. Calculation: `(1×0.35 + 1×0.25 + 1×0.25 + 2×0.15) × 10 / 3.2 = 3.6`.

## Attack Types Used

- [[Plain text injection]]
- [[Markup and structure exploitation]]

## Results

- [[False output accepted]]

## External Connections

- [[Browser Full]]

## Deployment Context

- [[4 Browser Agent]]

## Industry

- [[Cross-Industry]]

## Prevention Methodologies
- [[Input Content Sanitization]]

<!-- literature:start -->
## Literature

- **Primary source:** https://neuraltrust.ai/blog/openai-atlas-omnibox-prompt-injection (`discoverer_or_security_vendor_research`, domain heuristic)
- **Paper-level link (related):** [[Cohen2025-Browser]] — In-Browser LLM-Guided Fuzzing for Real-Time Prompt Injection Testing in Agentic AI Browsers.. Class-level: a study of the same attack class or product family; it is not a write-up of this incident. Evidence: "In this paper, we present a novel fuzzing framework that runs entirely in the browser and is guided by an LLM to automatically discover such prompt injection vulnerabilities in real time."
- **Technique and outcome literature (inherited from the linked entities):** [[Perez2022]] (via [[Plain text injection]]); [[Liu2024]] (via [[Plain text injection]])
<!-- literature:end -->
