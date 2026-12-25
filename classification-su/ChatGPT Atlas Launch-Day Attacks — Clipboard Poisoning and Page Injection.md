---
type: incident
date: "2025-10"
cve: "N/A"
evidence_type: "research"
source: "https://neuraltrust.ai/blog/openai-atlas-omnibox-prompt-injection"
tags: [incident]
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

---

## Annotation — fill in by reading the text above only. See [[Labeling Guide]].

**Priority (this is why the incident was chosen):**

### Deployment Context
- [[4 Browser Agent]]

### Industry
[[Cross-Industry]]

**Optional — fill if time allows:**

### Vector
Indirect

### Attack Types Used
- [[Markup and structure exploitation]]
- [[Plain text injection]]

### External Connections
- [[Browser Full]]

### Results
[[Data exfiltrated]]
[[Credentials stolen]]
## Prevention Methodologies

- [[Input Content Sanitization]]