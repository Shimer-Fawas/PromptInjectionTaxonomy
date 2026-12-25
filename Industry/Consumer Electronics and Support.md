---
type: industry
aliases: [Consumer Electronics, Customer Support, Vendor Support, Support Bot]
tags: [industry]
grounding: established
sources: ["[[Nassi2025-Invitation]]", "[[Zaman2026-Risk]]"]
---
Vendor customer-support and consumer-electronics deployments — brand support bots and device/product assistants fielding end-user queries on behalf of a specific company. The deployment carries the vendor's brand and often has web-facing exposure.

## Sector profile
- **Characteristic data:** customer support tickets, account/order data, product/knowledge-base content.
- **Regulatory regime:** consumer-protection, GDPR; sector-inherited.
- **Distinctive stakes:** brand/reputational damage and web-facing exposure (a support widget on the vendor's site is directly reachable by any visitor).

## Boundary rule — read before assigning
Use for vendor-branded support/device bots (Lenovo Lena chatbot). Its `deployment_context` is usually `1 Conversational Assistant`; the industry captures that it is a specific vendor's customer-facing support surface, not a general assistant. If the deployment is a broad enterprise agent rather than a customer-support widget, prefer [[Enterprise SaaS and Productivity]].

**Against [[E-Commerce and Retail]] — sort on what the deployment does for the customer.** Post-sale service for a vendor's own customers or devices (order status, returns, account help, troubleshooting) is **this**. Transacting and merchandising — listings, ads, recommendations, shopping and checkout — is [[E-Commerce and Retail]]. A retailer therefore appears on both sides: its returns-and-account bot is this vertical, its ad-review pipeline is the other.

<!-- literature:start -->
## Literature

**Grounding:** `established` (2 sources)

| Source | Relation | PRISMA status | Evidence (sentence from the record's abstract) |
|---|---|---|---|
| [[Nassi2025-Invitation]] | demonstrates | ai_include / human:pending | In this paper, we investigate the risk Promptware poses to users of Gemini-powered assistants (web application, mobile application, and Google Assistant). |
| [[Zaman2026-Risk]] | measures | ai_include / human:pending | ~ Smart home virtual assistants are increasingly powered by large language models to enable information retrieval and home device actuation. |
<!-- literature:end -->
