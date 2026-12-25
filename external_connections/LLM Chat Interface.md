---
type: external_connection
status: deprecated
aliases:
  - Chat UI
  - Web Interface
  - Rendered Chat Frontend
tags:
  - external-connection
  - deprecated
grounding: established
sources: ["[[Perez2022]]", "[[Liu2024]]"]
---

> [!warning] Deprecated 2026-07-17 — do not tag. Excluded from the labeling vocabulary.
> **Use [[Outbound HTTP Request]]** (or [[Custom HTTP]] for a fixed destination) instead.

## Why it was retired

The rendering pane is not an independent egress surface — it is a *mechanism* by which an outbound request is made. Every incident that tagged it also tagged the request it caused, so the connection carried no information the egress tag did not already carry.

**Verified at retirement:** all 6 incidents using it — CamoLeak, ChatGPT url_safe Azure Bypass, ChatGPT Custom Instructions Persistent Exfiltration, ChatGPT Image Prompt Injection, DeepSeek XSS Account Takeover, Lenovo Lena Chatbot XSS — **already carried [[Outbound HTTP Request]]**. Removing it lost nothing.

It also failed as a label in practice. Despite a narrow inclusion rule ("only when the rendering layer is actively exploited"), it scored **Cohen's kappa 0.51** between raters — one of the weakest connections in the vault — because "the system has a chat interface" is true of nearly every incident, and raters could not hold the line between *having* a pane and *exploiting* one. A connection that is universally implied cannot discriminate.

## Where its cases go now

| was tagged for… | now tag |
|---|---|
| markdown/HTML image causing an outbound fetch | [[Outbound HTTP Request]] |
| exfiltration to a hardcoded endpoint | [[Custom HTTP]] |
| XSS in the response pane leading to a request | [[Outbound HTTP Request]] |
| "the product has a chat box" | *nothing — this was never a connection* |

## Original definition (retained for history)

The browser-rendered web interface through which users interact with an LLM and receive its output. The security-relevant property is that LLM output is rendered as rich content — Markdown is converted to HTML, links become clickable, and images or external resources may be auto-fetched.

An attacker who could control LLM output could leverage the rendering layer to trigger outbound HTTP requests — via links, image pixels, or CSS imports — without user action beyond viewing the response.

<!-- literature:start -->
## Literature

**Grounding:** `established` (2 sources)

| Source | Relation | PRISMA status | Evidence (sentence from the record's abstract) |
|---|---|---|---|
| [[Perez2022]] | defines | ai_include / human:pending | — |
| [[Liu2024]] | defines | ai_include / human:pending | In particular, we propose a framework to formalize prompt injection attacks. |
<!-- literature:end -->
