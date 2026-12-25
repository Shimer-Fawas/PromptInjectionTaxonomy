---
type: external_connection
aliases:
  - Google Calendar
  - Outlook Calendar
  - scheduling API
  - appointment API
tags:
  - external-connection
canvas-edges: []
grounding: established
sources: ["[[Nassi2025-Invitation]]", "[[Chen2026-DTap]]", "[[Debenedetti2024]]"]
---

API access to a calendar service for reading events, creating meetings, managing invites, and checking availability. The agent operates with write access to a communication channel shared with other people.

## Agent Operations
- Query existing calendar events and participant availability
- Create and modify meetings
- Add or remove attendees from events
- Send meeting invites on behalf of the user
- Read meeting descriptions, notes, and linked documents
- Check availability across multiple participants for scheduling

## Injection Surface
Meeting descriptions, invite bodies, and event notes are the attack surface. An attacker who can place content in a calendar event the agent will read — an auto-processed invite or notes field — can redirect the agent's actions. Write access creates confused deputy risks: unauthorized meeting creation, attendee manipulation, or exfiltrating who the user meets with and when.

## Products
- Google Calendar API
- Microsoft Graph Calendar (Outlook / Exchange)
- Calendly API
- Apple Calendar via CalDAV
- Zoom Calendar integration

## Deployed Agents
- Microsoft 365 Copilot for Calendar
- Google Workspace Gemini scheduling features
- Executive assistant agents
- Personal AI assistants that auto-accept or draft meeting responses
- Scheduling automation tools (Reclaim.ai, Motion)

<!-- literature:start -->
## Literature

**Grounding:** `established` (3 sources)

| Source | Relation | PRISMA status | Evidence (sentence from the record's abstract) |
|---|---|---|---|
| [[Nassi2025-Invitation]] | demonstrates | ai_include / human:pending | In this paper, we investigate the risk Promptware poses to users of Gemini-powered assistants (web application, mobile application, and Google Assistant). |
| [[Chen2026-DTap]] | demonstrates | other_methods | (abstract not ingested; relation rests on the verified title and record) |
| [[Debenedetti2024]] | demonstrates | ai_include / human:pending | ~ We populate the environment with 97 realistic tasks (e.g., managing an email client, navigating an e-banking website, or making travel bookings), 629 security test cases, and various attack and defense paradigms from the literature. |
<!-- literature:end -->
