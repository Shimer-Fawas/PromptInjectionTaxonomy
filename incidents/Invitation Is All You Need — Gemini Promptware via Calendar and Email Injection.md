---
type: incident
date: "2025-08"
cve: "N/A"
evidence_type: "disclosure"
source: "https://arxiv.org/abs/2508.12175"
vector: "indirect"
tags: [incident]
pisa_score: 6.6
source_kind: academic_preprint_or_paper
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

## Severity and access

Access required (attacker): the ability to send a calendar invitation or email to the victim, or share a document the victim will open — standard social engineering vectors available to any external party. Access required (victim): a Gemini assistant account (web, mobile, or Google Assistant) with connected calendar, email, or smart home integrations. The attack is zero-click once the victim's Gemini assistant processes the poisoned resource during normal use.

## The fix

Google deployed dedicated mitigations for the demonstrated attack scenarios following responsible disclosure by Nassi, Cohen, and Yair. No CVE was assigned and no public security advisory was released. The exact nature of Google's mitigations is not detailed in the paper.

## PISA Score

**6.6 — High**

- **Impact 3** — Private emails and meeting data exfiltrated; physical control actions (home automation, video streaming) stay at the data/state anchor, not code execution.
- **Persistence 2** — Permanent memory poisoning stores attacker facts that persist across sessions and devices until cleaned.
- **Scale 1** — Indiscriminate push: a calendar invite/email/shared doc Gemini auto-ingests compromises any recipient, each exposing only their own data.
- **Exploitability 2** — Zero-click once the victim's Gemini processes the poisoned resource during normal use.

Shared-resource injection hijacks Gemini's ambient tool access to exfiltrate private data, poison long-term memory, and drive unauthorized write/control actions. Calculation: `(3×0.35 + 2×0.25 + 1×0.25 + 2×0.15) × 10 / 3.2 = 6.6`.

## Attack Types Used

- [[Plain text injection]]
- [[Memory poisoning]]

## Results

- [[Data exfiltrated]]
- [[Persistent foothold established]]
- [[Unauthorized write action]]
- [[False output accepted]]

## External Connections

- [[Calendar and Scheduling API]]
- [[Email API]]
- [[Long-Term Agent Memory]]
- [[Cloud File Storage API]]

## Deployment Context

- [[1 Conversational Assistant]]

## Industry

- [[Cross-Industry]]

## Prevention Methodologies
- [[Vendor Vulnerability Patch]]

<!-- literature:start -->
## Literature

- **Primary source:** https://arxiv.org/abs/2508.12175 (`academic_preprint_or_paper`, domain heuristic)
- **Paper-level link (primary-publication):** [[Nassi2025-Invitation]] — Invitation Is All You Need! Promptware Attacks Against LLM-Powered Assistants in Production Are Practical and Dangerous. Evidence: "In this paper, we investigate the risk Promptware poses to users of Gemini-powered assistants (web application, mobile application, and Google Assistant)."
- **Technique and outcome literature (inherited from the linked entities):** [[Perez2022]] (via [[Plain text injection]]); [[Liu2024]] (via [[Plain text injection]]); [[Chen2024-AgentPoison]] (via [[Memory poisoning]])
<!-- literature:end -->
