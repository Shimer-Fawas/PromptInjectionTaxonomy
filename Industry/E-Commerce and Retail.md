---
type: industry
aliases: [E-Commerce, Ecommerce, Retail, Advertising, Marketplace]
tags: [industry]
grounding: established
sources: ["[[Mao2026-AgenticCommerceSoK]]", "[[Debi2026-Whispers]]", "[[Louck2026-AP2]]", "[[Chen2026-Pays]]", "[[Pachaiyappan2026-Commerce]]"]
---
Online retail, marketplaces, and advertising — product listings, ad review, shopping assistants, and recommendation systems. Third-party sellers and advertisers supply content the LLM ingests, making the seller/advertiser a first-class attacker.

## Sector profile
- **Characteristic data:** product/ad listings, seller submissions, buyer PII and payment context, recommendation state/memory.
- **Regulatory regime:** consumer-protection / advertising standards, PCI-DSS where payments touch, GDPR.
- **Distinctive stakes:** direct monetisation of the attack — fraudulent-listing approval, recommendation poisoning for commercial gain.

## Boundary rule — read before assigning
Use for retail/ad deployments where seller- or advertiser-submitted content is the input (Unit 42 E-Commerce ad-review moderation bypass, Microsoft AI Recommendation Poisoning). When the deployment's *job* is adjudicating that content its `deployment_context` is `6 Content Moderation Agent`; the industry is still this.

**Against [[Consumer Electronics and Support]] — sort on what the deployment does for the customer.** Transacting and merchandising (listings, ads, recommendations, shopping and checkout) is **this**. Post-sale service for a vendor's own customers or devices (order status, returns, account help, troubleshooting) is [[Consumer Electronics and Support]]. A retailer therefore appears on both sides: its ad-review pipeline is this vertical, its returns-and-account bot is the other.

<!-- literature:start -->
## Literature

**Grounding:** `established` (5 sources)

| Source | Relation | PRISMA status | Evidence (sentence from the record's abstract) |
|---|---|---|---|
| [[Mao2026-AgenticCommerceSoK]] | surveys | other_methods | (abstract not ingested; relation rests on the verified title and record) |
| [[Debi2026-Whispers]] | demonstrates | ai_include / human:pending | This paper presents a systematic red-teaming evaluation of AP2 and identifies vulnerabilities arising from prompt injection. |
| [[Louck2026-AP2]] | proposes-defence | other_methods | (abstract not ingested; relation rests on the verified title and record) |
| [[Chen2026-Pays]] | related | ai_include / human:pending | To capture these properties, we introduce StakeBench, a stakeholder-centric benchmark that systematically categorizes and attributes harm in real-world web agent systems for online shopping. |
| [[Pachaiyappan2026-Commerce]] | related | ai_likely_exclude / human:pending | In this paper, we perform a detailed analysis of current market trends, security vulnerabilities, and case studies of the agentic commerce implementations. |
<!-- literature:end -->
