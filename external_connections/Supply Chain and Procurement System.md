---
type: external_connection
aliases:
  - SAP Ariba
  - SAP SCM
  - Oracle SCM Cloud
  - Coupa
  - NetSuite Supply Chain
  - supply chain management
  - procurement system
  - inventory management
  - purchase order system
  - vendor management
tags:
  - external-connection
grounding: partial
sources: ["[[Watson2026-Spec]]"]
---

Combined supply chain management and procurement platform covering inventory levels, production planning, purchase order management, vendor onboarding, and sourcing. Agents here operate with authority over physical goods flows and supplier relationships — with direct operational and financial consequences.

## Agent Operations
- Query stock levels and material availability
- Release or block production orders
- Create and approve purchase orders
- Onboard and manage vendors and suppliers
- Analyze and compare supplier bids
- Schedule maintenance and field service
- Optimize logistics routes and delivery schedules
- Classify goods for international trade and customs

## Injection Surface
The attack surface spans both directions: inbound supplier content (bid documents, onboarding forms, invoice attachments) and internal operational data (production schedules, inventory records). Poisoned vendor documents processed by a sourcing agent can result in rogue vendor approval — adding attacker-controlled suppliers to the approved list. An agent with production order release authority is an operational disruption target: injected instructions that falsify material availability checks can halt manufacturing.

## Products
- SAP Ariba (procurement)
- SAP S/4HANA SCM
- Oracle SCM Cloud
- Coupa
- NetSuite Supply Chain
- Kinaxis
- Blue Yonder

## Deployed Agents
- SAP Joule Production Planning Agent (autonomous order release)
- SAP Joule Maintenance Planner Agent
- SAP Joule Field Service Dispatcher Agent
- SAP Joule Sourcing Events Agent
- SAP Joule Bid Analysis Agent
- SAP Joule Supplier Onboarding Agent
- SAP Joule International Trade Classification Agent

<!-- literature:start -->
## Literature

**Grounding:** `partial` (1 sources)

| Source | Relation | PRISMA status | Evidence (sentence from the record's abstract) |
|---|---|---|---|
| [[Watson2026-Spec]] | related | ai_include / human:pending | This work aims to address this core inquiry by examining how a variety of prompt injection attacks can compromise LLMs with industrial document generation tasks. |
<!-- literature:end -->
