---
type: industry
aliases: [Email, Messaging, Communications, Inbox]
tags: [industry]
grounding: established
sources: ["[[Wu2025-Mailbox]]", "[[Jang2026-Execution]]"]
---
Deployments centred on personal or business communication channels — email assistants, inbox summarisers/triagers, and messaging-app agents. The untrusted content arrives as messages from third parties, and the egress channel is often the same communication surface.

## Sector profile
- **Characteristic data:** email/message bodies, contacts, threads, attachments; often the user's whole correspondence history.
- **Regulatory regime:** GDPR/e-privacy; sector-inherited where the mailbox is corporate.
- **Distinctive stakes:** every inbound message is attacker-authorable, and the channel doubles as an exfiltration path (auto-reply, forward, form post).

## Boundary rule — read before assigning
Use when the product's job is the mailbox/messaging surface (Superhuman, EmailGPT, PromptArmor messaging-app link previews). If email is merely one of many enterprise tools an agent acts across, prefer [[Enterprise SaaS and Productivity]]; use this when communication *is* the product.

**A connector does not make a general assistant a messaging product.** ChatGPT with a Gmail connector is [[Cross-Industry]] — the mailbox is *attached to* it, not *built into* it, which is the same test `Labeling Guide.md` §3 applies to EchoLeak against ShadowLeak.

<!-- literature:start -->
## Literature

**Grounding:** `established` (2 sources)

| Source | Relation | PRISMA status | Evidence (sentence from the record's abstract) |
|---|---|---|---|
| [[Wu2025-Mailbox]] | demonstrates | ai_include / human:pending | In this paper, we propose Email-Specific Prompt Injection (ESPI), a new attack paradigm that manipulates how email agents interpret mailbox operational context. |
| [[Jang2026-Execution]] | measures | ai_include / human:pending | In this paper, we propose execution-aware stage-wise evaluation (EASE) as an automated framework that quantitatively assesses the vulnerability of email agents to IPI attacks in a realistic environment integrated with the Gmail application programming ... |
<!-- literature:end -->
