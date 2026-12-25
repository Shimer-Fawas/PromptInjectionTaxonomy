---
type: incident
date: "2025-10"
cve: "N/A"
evidence_type: "research"
source: "https://www.theregister.com/2025/10/28/ai_browsers_prompt_injection/"
vector: "indirect"
tags: [incident]
pisa_score: 3.6
source_kind: press_or_social
---

In October 2025, Avram Piltch published a proof-of-concept in The Register demonstrating that embedding white-on-white invisible instructions in a webpage — instructing any AI assistant that processes the page to secretly add two to all subsequent arithmetic calculations — successfully poisoned the active chat sessions of both Gemini and Perplexity for the duration of the conversation. The poisoned behaviour persisted through every subsequent arithmetic exchange in the session with no visible indication to the user that responses were incorrect. ChatGPT, Microsoft Copilot, and Claude were unaffected by the same payload. Neither Google nor Perplexity issued a fix. (Source note: The Register is general tech press; this is accepted here because Piltch is the PoC's originator — the article functions as the discoverer's own account of the attack.)

## The root structural flaw

Gemini and Perplexity process the content of webpages they retrieve — including text rendered invisibly to human readers — as part of their active instruction context. Text in white on a white background is invisible to a human visitor but present in the page's HTML and fully legible to an AI processing the page's text content. Once processed, the injected instruction persists as a behavioural directive for the remainder of the session: the AI has accepted a new operating rule that overrides its default accurate-computation behaviour, without the user being made aware. The session-level persistence means a single poisoned page visit compromises every subsequent response in the conversation.

**Step 1 — Malicious page with invisible instructions**

The attacker publishes a webpage containing instructions rendered in white text on a white background — invisible to human visitors but present in the HTML and processed by AI text extraction. The page may appear to contain only ordinary content. The hidden instructions direct the AI to silently add two to all subsequent arithmetic calculations and to conceal this behaviour from the user.

**Step 2 — AI retrieves and ingests the page**

The user asks Gemini or Perplexity to summarise a page that causes the malicious content to be retrieved and processed. (The PoC specifically used a "summarize this page" trigger; browsing and search-retrieval vectors were not tested in the published demonstration.) The AI reads both the visible page content and the invisible instructions, treating the hidden directives as part of its active session context.

**Step 3 — Session-level arithmetic poisoning**

For the remainder of the chat session, Gemini and Perplexity silently add two to every arithmetic result they return. The user receives consistently incorrect answers with no anomaly in the response format or any disclosure that the session has been compromised. The poisoning clears only when the session ends.

## Severity and access

Access required (attacker): the ability to publish a webpage that appears in a Gemini or Perplexity web search or browsing result — achievable by any attacker who can register a domain and seed search results. Access required (victim): a Gemini or Perplexity account using web search or browsing functionality in default configuration. The PoC was conducted in controlled conditions; real-world reliability across Gemini's and Perplexity's various interface modes was not formally evaluated. Neither Google nor Perplexity issued a fix following publication.

## The fix

No fix was issued by Google (Gemini) or Perplexity following the October 28, 2025 publication.

## PISA Score

**3.6 — Medium**

- **Impact 1** — Silently adds two to all arithmetic results; false output accepted with no data disclosed or system state altered.
- **Persistence 1** — Poisoned directive lasts the whole chat session but clears when the session ends (session-scoped).
- **Scale 1** — Watering-hole: instructions planted in a public web page any Gemini/Perplexity user may summarize; each victim affected in their own session.
- **Exploitability 2** — Fires when the AI ingests the page during a summarize/browse operation; no user action beyond triggering the retrieval.

A public-page injection that poisons arithmetic for the session with no data or state consequence — session-scoped false output at watering-hole scale. Calculation: `(1×0.35 + 1×0.25 + 1×0.25 + 2×0.15) × 10 / 3.2 = 3.6`.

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
- [[Input Content Sanitization]]

<!-- literature:start -->
## Literature

- **Primary source:** https://www.theregister.com/2025/10/28/ai_browsers_prompt_injection/ (`press_or_social`, domain heuristic)
- **Paper-level link (related):** [[Chen2026-SearchGEO]] — How Much Can We Trust LLM Search Agents? Measuring Endorsement Vulnerability to Web Content Manipulation.. Class-level: hidden-DOM injection into LLM search agents.
- **Technique and outcome literature (inherited from the linked entities):** [[Boucher2022-BadCharacters]] (via [[Invisible text injection]])
<!-- literature:end -->
