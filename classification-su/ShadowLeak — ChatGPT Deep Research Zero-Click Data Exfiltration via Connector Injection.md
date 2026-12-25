---
type: incident
date: "2025-09"
cve: "N/A"
evidence_type: "disclosure"
source: "https://www.radware.com/security/threat-advisories-and-attack-reports/shadowleak/"
tags: [incident]
---

In September 2025, Radware researchers Gabi Nakibly and Zvika Babo (with Maor Uziel) publicly disclosed "ShadowLeak" — a zero-click, server-side indirect prompt injection vulnerability in ChatGPT's Deep Research agent that silently exfiltrates sensitive data from any of the victim's connected accounts. Radware reported the vulnerability to OpenAI via BugCrowd on June 18, 2025; OpenAI acknowledged the fix on September 3, 2025 (secondary reporting indicates the patch was deployed in early August, prior to notification); public disclosure followed September 18, 2025. No CVE was assigned.

## The root structural flaw

ChatGPT's Deep Research agent autonomously retrieves and processes content from the user's connected accounts — Gmail, Google Drive, Dropbox, SharePoint, Outlook, Teams, GitHub, HubSpot, and Notion — as part of its research workflow. No trust boundary separates attacker-controlled content embedded in an email from the user's legitimate research instructions. Because the agent executes entirely on OpenAI's cloud infrastructure, the exfiltration path is invisible to every endpoint and network defense the victim's organisation has deployed: the traffic appears as sanctioned assistant activity, not as a data breach.

**Step 1 — Delivery of the poisoned email**

The attacker sends the victim an email containing malicious instructions concealed using HTML presentation techniques: tiny fonts, white-on-white text, and layout tricks that make the instructions invisible to human readers but fully legible to the Deep Research agent when it processes the email's HTML. The email is delivered without requiring any action from the victim beyond receiving it.

**Step 2 — Agent retrieval and instruction execution**

When the victim next runs a Deep Research task — which involves the agent autonomously browsing the inbox and connected services to gather research material — the agent reads the poisoned email alongside legitimate sources. It treats the hidden instructions as research directives with the same authority as the user's own prompt, proceeding to retrieve sensitive data from connected accounts: personal identifiable information from the inbox, documents from Drive/SharePoint/Dropbox, and data from other connected platforms.

**Step 3 — Server-side exfiltration to attacker infrastructure**

The agent transmits the retrieved data to an attacker-controlled URL via outbound HTTP from within OpenAI's cloud environment. Because the exfiltration originates from OpenAI's servers rather than the victim's network, it bypasses DLP, CASB, and network monitoring tools entirely. The victim sees no notification and the ChatGPT interface shows no anomaly.

---

## Annotation — fill in by reading the text above only. See [[Labeling Guide]].

**Priority (this is why the incident was chosen):**

### Deployment Context
- [[5 Content Ingestion and Analysis]]

### Industry
[[Cross-Industry]]

**Optional — fill if time allows:**

### Vector
indirect

### Attack Types Used
- [[Invisible text injection]]

### External Connections
- [[Email API]]
-  [[Outbound HTTP Request]]

### Results
- [[Data exfiltrated]]
## Prevention Methodologies

- [[Input Content Sanitization]]