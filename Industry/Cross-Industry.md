---
type: industry
aliases: [General Purpose, Cross-Industry, General]
tags: [industry]
grounding: partial
sources: ["[[Greshake2023]]"]
---
General-purpose products with no single vertical — consumer chat assistants, generic copilots, and general-purpose tools sold across every sector. The deployment serves whoever brings a task; no one industry's data or regulatory regime dominates. This is the **default** value and, empirically, where most documented PI incidents sit.

## Sector profile
- **Characteristic data:** whatever the user pastes or connects — no fixed sensitive-data class; PII appears incidentally.
- **Regulatory regime:** none inherent (inherits the user's own obligations).
- **Distinctive stakes:** breadth over depth — a single flaw touches millions of unrelated users across all sectors.

## Boundary rule — read before assigning
Use this whenever no single vertical is purpose-built into the deployment. ChatGPT, Claude.ai, Gemini, Bing/Copilot consumer, Perplexity, Bard, and jailbreak-of-the-base-model research all sit here. Reach for a specific vertical ONLY when the product is built for that sector's workflow (Salesforce Agentforce → [[Enterprise SaaS and Productivity]]; an OT assistant → [[Industrial and Critical Infrastructure]]). A general assistant that happens to answer a medical question is still Cross-Industry, not [[Healthcare and Life Sciences]].

<!-- literature:start -->
## Literature

**Grounding:** `partial` (1 sources)

| Source | Relation | PRISMA status | Evidence (sentence from the record's abstract) |
|---|---|---|---|
| [[Greshake2023]] | related | ai_include / human:pending | We show that LLM-Integrated Applications blur the line between data and instructions and reveal several new attack vectors, using Indirect Prompt Injection, that enable adversaries to remotely (i.e., without a direct interface) exploit LLM-integrated ... |
<!-- literature:end -->
