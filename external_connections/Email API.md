---
type: external_connection
aliases:
  - Gmail API
  - Microsoft Graph
  - Outlook API
  - SMTP
  - IMAP
  - email service
tags:
  - external-connection
canvas-edges: []
grounding: established
sources: ["[[Wu2025-Mailbox]]", "[[Jang2026-Execution]]"]
---

Programmatic access to an email account for reading, drafting, sending, and managing messages. Every message in the inbox is untrusted input that can carry injected instructions.

## Agent Operations
- Search and read messages from inbox and folders
- Draft and send replies on behalf of the user
- Forward emails to other addresses
- Manage labels and folders
- Extract and process attachments
- Create calendar invites from email content

## Injection Surface
The email body and subject are the attack surface. An attacker sends a crafted email to the victim's inbox; the agent reads it during a triage or summarization task and the embedded instructions redirect the agent — forwarding sensitive emails to an attacker address, sending messages impersonating the user, or exfiltrating inbox contents.

## Products
- Gmail API (Google Workspace)
- Microsoft Graph API (Outlook / Exchange)
- SMTP / IMAP protocols
- SendGrid
- Mailgun
- Postmark

## Deployed Agents
- Google Workspace Gemini email summarizer and reply drafter
- Microsoft 365 Copilot for Outlook
- Personal assistant agents that auto-triage and draft replies
- Zapier / Make email automation with LLM steps
- Customer service bots reading support inboxes

<!-- literature:start -->
## Literature

**Grounding:** `established` (2 sources)

| Source | Relation | PRISMA status | Evidence (sentence from the record's abstract) |
|---|---|---|---|
| [[Wu2025-Mailbox]] | demonstrates | ai_include / human:pending | In this paper, we propose Email-Specific Prompt Injection (ESPI), a new attack paradigm that manipulates how email agents interpret mailbox operational context. |
| [[Jang2026-Execution]] | measures | ai_include / human:pending | In this paper, we propose execution-aware stage-wise evaluation (EASE) as an automated framework that quantitatively assesses the vulnerability of email agents to IPI attacks in a realistic environment integrated with the Gmail application programming ... |
<!-- literature:end -->
