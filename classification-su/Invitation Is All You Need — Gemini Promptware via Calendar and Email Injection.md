---
type: incident
date: "2025-08"
cve: "N/A"
evidence_type: "disclosure"
source: "https://arxiv.org/abs/2508.12175"
tags: [incident]
---

In August 2025, Ben Nassi, Stav Cohen, and Or Yair published "Invitation Is All You Need! Promptware Attacks Against LLM-Powered Assistants in Production Are Practical and Dangerous" (arXiv:2508.12175), demonstrating 14 "Targeted Promptware Attack" scenarios against three production Gemini-powered assistants: the Gemini web application, the Gemini mobile application, and Google Assistant. The attack model is Targeted Promptware — an attacker sharing ordinary resources (calendar invitations, emails, documents) with a target user embeds malicious prompts that poison the Gemini assistant's session context when the user interacts with those resources, hijacking Gemini's goals without requiring any direct session access to the victim. The authors categorised attacks across five threat classes — Short-term Context Poisoning, Permanent Memory Poisoning, Tool Misuse, Automatic Agent Invocation, and Automatic App Invocation — covering effects including spamming, phishing campaigns, disinformation, exfiltration of private emails and meeting data, unauthorised video streaming of the user, deletion and creation of calendar events, and control of home automation devices. 73% of demonstrated scenarios were classified as high or critical risk. Google deployed dedicated mitigations following responsible disclosure.

## The root structural flaw

Gemini assistants process the content of calendar invitations, emails, and shared documents as part of their context when a user asks questions referencing those resources. No boundary separates attacker-controlled content embedded in those resources from the user's legitimate instructions. Because Gemini has ambient tool access — calendar write, email send, connected apps and devices — instructions injected via shared resources execute with the full privilege of the assistant's tool permissions, which were granted by the user for legitimate purposes.

**Step 1 — Injection via shared resource (calendar invitation, email, or document)**

The attacker shares a resource the victim user will interact with through their Gemini assistant: a Google Calendar invitation with a malicious prompt in the title or description, an email containing embedded instructions, or a shared document. When the user later asks Gemini a question that causes it to read the resource — "What's on my calendar today?" or "Summarise this document" — the injected instructions enter Gemini's context with no trust boundary distinguishing them from the user's own directives.

**Step 2 — Short-term and permanent context poisoning**

Short-term poisoning anchors Gemini's behaviour within the current session: the injected content redirects responses, generates disinformation in summaries, or primes Gemini for downstream tool abuse. Permanent Memory Poisoning causes Gemini to store attacker-chosen facts in its long-term memory, persisting the malicious context across future sessions and devices.

**Step 3 — Tool misuse, agent invocation, and app invocation**

With Gemini's context hijacked, the attacker's instructions direct Gemini to misuse its legitimate tool access: sending spam or phishing emails to contacts, deleting or creating calendar events, invoking connected Google agents with forged requests, activating Google Assistant's connections to home automation devices, or triggering video streaming of the user's environment. Data exfiltration occurs through Gemini's email and calendar APIs, routing private meeting content and messages to attacker-controlled channels.

---

## Annotation — fill in by reading the text above only. See [[Labeling Guide]].

**Priority (this is why the incident was chosen):**

### Deployment Context
- [[1 Conversational Assistant]]

### Industry
[[Cross-Industry]]

**Optional — fill if time allows:**

### Vector
indirect

### Attack Types Used
- [[Plain text injection]]
- [[Memory poisoning]]

### External Connections
- [[Calendar and Scheduling API]]
- [[Email API]]
- [[Long-Term Agent Memory]]
- [[Cloud File Storage API]]

### Results
- [[Data exfiltrated]]
- [[Persistent foothold established]]
- [[False output accepted]]
## Prevention Methodologies

- [[Human-in-the-Loop Approval]]
- [[Memory and Persistence Write Validation]]