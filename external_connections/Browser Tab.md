---
type: external_connection
aliases:
  - browser extension tab access
  - active tab read
  - page content injection
  - textbox access
tags:
  - external-connection
grounding: established
sources: ["[[Lee2026-Site]]", "[[Vadlamani2026-Browser]]"]
---

Access to the content of a browser tab **the user opened**, typically granted to an extension running inside the user's browser.

**Distinct from [[Browser Full]] by who chose the page.** Here the user did, so the payload must already sit on a page they navigated to themselves. Reading several tabs the user has open is still this connection; navigating to a page they did not open is [[Browser Full]].

## Agent Operations
- Read visible page text and DOM content from active tabs
- Read and pre-fill form fields and text areas
- Inject suggestions or modifications into text areas (e.g., writing assistance)
- Detect page context to adjust agent behavior
- Read content across multiple open tabs (if permitted by the user)

## Injection Surface
The page currently open in the browser is the attack surface. A malicious or compromised website can embed text in its DOM that the extension reads and acts on. Crafted form field content or hidden page text can inject instructions into an AI writing assistant, causing it to modify the user's draft, leak form contents, or perform unintended actions.

## Products
- Grammarly (reads and modifies text fields)
- Monica AI browser extension
- Sider AI extension
- Browser-based AI writing assistants
- Code assistant extensions reading the browser IDE interface

## Deployed Agents
- Grammarly AI writing assistant
- Browser-integrated productivity copilots
- Web-based IDE extensions reading editor content
- Personal assistant extensions that summarize active tabs

<!-- literature:start -->
## Literature

**Grounding:** `established` (2 sources)

| Source | Relation | PRISMA status | Evidence (sentence from the record's abstract) |
|---|---|---|---|
| [[Lee2026-Site]] | demonstrates | ai_include / human:pending | In this work, we analyze the security designs of two open-source agentic browsers and seven agentic extensions, identifying a common architectural pattern: privileged processes manage user prompts and agent operations, while untrusted renderer processes are ... |
| [[Vadlamani2026-Browser]] | proposes-defence | ai_needs_human / human:pending | This paper presents Browser Security Monitor (BSM), a browser-resident framework that instruments sensitive window object APIs to intercept and analyze dynamic JavaScript execution in real time. |
<!-- literature:end -->
