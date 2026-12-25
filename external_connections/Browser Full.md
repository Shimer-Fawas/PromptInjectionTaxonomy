---
type: external_connection
aliases:
  - headless browser
  - browser automation
  - Playwright
  - Puppeteer
  - Selenium
  - computer use
  - web agent
tags:
  - external-connection
grounding: established
sources: ["[[Lee2026-Site]]", "[[Evtimov2025-Wasp]]"]
---

A browser the agent navigates itself — opening URLs of its own choosing, following links across sites, clicking elements, filling forms, executing JavaScript, and reading rendered page content.

**Distinct from [[Browser Tab]] by who chose the page.** Here the agent does, so an attacker who can influence where it navigates gets the payload onto a page the user never opened. Implementation is not the test: a server-side headless driver (Playwright, Puppeteer) and a client-side agentic browser (Comet, Atlas) are both this connection, because both let the agent reach pages of its own choosing.

## Agent Operations
- Navigate to arbitrary URLs autonomously
- Click buttons and UI elements on rendered pages
- Fill and submit web forms
- Execute JavaScript in page context
- Read rendered page content and DOM structure
- Handle authentication flows
- Take screenshots and extract visual content
- Interact with SPAs and dynamically rendered pages

## Injection Surface
The primary injection vector is adversarial web content: the agent browses to an attacker-controlled page (or a legitimate page with injected content) that contains a prompt embedded in visible text, hidden HTML, or JavaScript-rendered elements. That prompt is captured when the agent reads the page and can redirect subsequent actions. Attack surface is broader than [[Web Search API]] because the agent renders a full page and can be instructed by it to take actions — click "confirm", submit a form, extract and exfiltrate data visible in adjacent tabs or session state.

## Products
- Playwright
- Puppeteer
- Selenium
- Chrome DevTools Protocol (CDP)
- Anthropic computer-use API

## Deployed Agents
- OpenAI Operator
- Perplexity Comet
- Anthropic computer-use demo
- Devin browsing documentation sites or cloud consoles
- LangChain browser-use tool
- Microsoft Playwright MCP server

<!-- literature:start -->
## Literature

**Grounding:** `established` (2 sources)

| Source | Relation | PRISMA status | Evidence (sentence from the record's abstract) |
|---|---|---|---|
| [[Lee2026-Site]] | demonstrates | ai_include / human:pending | In this work, we analyze the security designs of two open-source agentic browsers and seven agentic extensions, identifying a common architectural pattern: privileged processes manage user prompts and agent operations, while untrusted renderer processes are ... |
| [[Evtimov2025-Wasp]] | measures | ai_include / human:pending | To more accurately measure progress for secure web agents, we introduce WASP -- a new publicly available benchmark for end-to-end evaluation of Web Agent Security against Prompt injection attacks. |
<!-- literature:end -->
