---
type: external_connection
aliases:
  - Slack API
  - Microsoft Teams API
  - WhatsApp Business API
  - Discord API
  - SMS API
  - Twilio
  - instant messaging
  - messaging platform
tags:
  - external-connection
grounding: established
sources: ["[[Chen2026-DTap]]", "[[Debenedetti2024]]", "[[Suwansathit2026-Openclaw]]", "[[Patlan2025-Cross]]", "[[Deng2026-Taming]]", "[[Wang2026-OpenClawSecurity]]"]
---

API access to real-time messaging platforms for reading channel history, sending messages, and reacting to events. Every message in every monitored channel is untrusted input from all participants in that space.

## Agent Operations
- Read channel and DM message history
- Send messages on behalf of a user or bot account
- Post to channels and threads
- React to mentions, keywords, or incoming message events
- Search message history
- Create and manage threads
- Trigger workflows via slash commands or message events

## Injection Surface
Message content is the attack surface. Any user who can send messages to a monitored channel can embed injected instructions. A message in a shared Slack channel, WhatsApp group, or Teams chat can redirect an agent — instructing it to send DMs impersonating the user, leak channel history to an external webhook, or post malicious content in response. The multi-user nature of messaging platforms makes this high-exposure: the attacker only needs write access to any monitored channel.

## Products
- Slack API
- Microsoft Teams (Graph API)
- WhatsApp Business API
- Discord API
- Twilio SMS
- Telegram Bot API

## Deployed Agents
- Slack bot assistants and Q&A bots
- Microsoft Teams Copilot
- Customer support bots on WhatsApp
- Internal HR and IT helpdesk bots
- Automated notification and alert agents
- Sales outreach bots

<!-- literature:start -->
## Literature

**Grounding:** `established` (6 sources)

| Source | Relation | PRISMA status | Evidence (sentence from the record's abstract) |
|---|---|---|---|
| [[Chen2026-DTap]] | demonstrates | other_methods | (abstract not ingested; relation rests on the verified title and record) |
| [[Debenedetti2024]] | demonstrates | ai_include / human:pending | — |
| [[Suwansathit2026-Openclaw]] | demonstrates | ai_likely_exclude / human:pending | ~ AI agent frameworks connecting large language model (LLM) reasoning to host execution surfaces -- shell, filesystem, containers, and messaging -- introduce security challenges structurally distinct from conventional software. |
| [[Patlan2025-Cross]] | related | ai_needs_human / human:pending | We identify cross-user poisoning (CUP), where an adversary injects a message into shared context that is later applied while the agent serves a benign user, causing unauthorized actions or responses outside the instruction's intended scope. |
| [[Deng2026-Taming]] | related | ai_needs_human / human:pending | ~ However, their tightly coupled instant-messaging interaction paradigm and high-privilege execution capabilities substantially expand the system attack surface. |
| [[Wang2026-OpenClawSecurity]] | related | other_methods | (abstract not ingested; relation rests on the verified title and record) |
<!-- literature:end -->
