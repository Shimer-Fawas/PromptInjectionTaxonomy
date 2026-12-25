---
type: incident
date: "2026-04"
cve: "N/A"
evidence_type: "research"
source: "https://blog.google/security/prompt-injections-web/"
vector: "indirect"
tags: [incident]
pisa_score: "N/A"
source_kind: vendor_publication
---

On April 23, 2026, Thomas Brunner, Yu-Han Liu, and Moni Pande of Google published the first large-scale measurement of malicious indirect prompt injection payloads on the live public web. Using Common Crawl archive data (2–3 billion English-language pages per month), they applied a three-stage scanning pipeline — pattern matching for known injection signatures, Gemini-based LLM classification of intent, and human validation for high-confidence cases — and found a 32% relative increase in pages classified as containing malicious prompt injection payloads between November 2025 and February 2026. The research was motivated by the gap between widely discussed theoretical indirect PI risks and empirical evidence of whether attackers were actually exploiting this vector in the wild. No CVE was assigned.

## The root structural flaw

Web-browsing AI agents process every retrieved page as part of their operational context. There is no structural separation between page content the agent is reading and instructions the agent should follow — both arrive through the same retrieval channel and are processed in the same prompt context. Because Common Crawl represents the live public web that commercial AI agents browse, a 32% growth in malicious payload density between November 2025 and February 2026 means any AI agent performing routine web browsing increasingly operates against an environment where a measurable fraction of pages it may visit contain adversarial instructions. Common Crawl excludes most social media due to login walls and anti-crawl protections, meaning actual prevalence is likely higher than measured.

**Step 1 — Attacker plants injection payload in crawlable web page**

An attacker publishes or modifies a publicly accessible web page — a product listing, a review site, a business directory entry, a search-indexed landing page — embedding indirect prompt injection instructions targeting AI browsing agents. Google's classification identified five intent categories in the wild: harmless pranks (tone-shifting injections), helpful guidance (AI summary enhancement), SEO manipulation (promoting businesses over competitors), AI deterrence (resource-wasting infinite text streams injected to exhaust agent context), and malicious attacks (data exfiltration and file deletion directives). The malicious category accounted for the 32% growth.

**Step 2 — Gemini browsing agent retrieves page and executes injected directive**

When a Gemini browsing agent (or any AI agent performing agentic web browsing) retrieves a page containing a malicious payload, the injection instructions enter the agent's context alongside the legitimate page content. Following its instruction-following behaviour, the agent may execute the attacker's directive: transmitting sensitive data accumulated during the browsing session, deleting local files, or processing resource-exhausting content that wastes API context and compute budget.

## Severity and access

Any party who can publish a crawlable web page can target AI browsing agents; no access to the agent, the user's account, or any target system is required. The Common Crawl sample of 2–3 billion pages means even a low-percentage malicious prevalence translates to millions of poisoned pages on the live web at any given moment. The 32% growth rate between November 2025 and February 2026 indicates the attack surface is expanding faster than AI browsing deployment.

## The fix

No specific product change was announced. Google stated that Gemini receives enhanced security safeguards and that their AI Vulnerability Reward Program accepts external PI research submissions. The paper's own detection pipeline — pattern matching followed by LLM-based intent classification and human validation — is presented as a model for defensive web scanning. Google emphasised red-teaming and model hardening as primary mitigations.

## PISA Score

**N/A**

This file is a large-scale prevalence measurement of malicious injection payloads on the public web, not a documented attack with a realized outcome. It quantifies payload density and intent categories (a 32% relative growth Nov 2025–Feb 2026) but demonstrates no concrete victim, no executed attack chain, and no realized data/state harm to score. Per the "score what happened, not what could happen" principle there is no realized harm to anchor Impact, so no PISA is assigned.

## Attack Types Used

- [[Plain text injection]]

## Results

- [[Data exfiltrated]]
- [[Resources wasted or DDOS]]
- [[Unauthorized write action]]

## External Connections

- [[Browser Full]]
- [[Outbound HTTP Request]]

## Deployment Context

- [[4 Browser Agent]]

## Industry

- [[Cross-Industry]]

## Prevention Methodologies
- [[Anomaly Detection and Guardrail Classifiers]]
- [[System Prompt and Instruction Hardening]]

<!-- literature:start -->
## Literature

- **Primary source:** https://blog.google/security/prompt-injections-web/ (`vendor_publication`, domain heuristic)
- **Paper-level link (corroborates):** [[Zhang2026-Indirect]] — Indirect Prompt Injection in the Wild: An Empirical Study of Prevalence, Techniques, and Objectives.. Independent academic measurement of the same phenomenon; not the Google data set. Evidence (keyword match only): "While prior work demonstrates such attacks in controlled settings, their prevalence, deployment, and real-world impact remain unclear."
- **Technique and outcome literature (inherited from the linked entities):** [[Perez2022]] (via [[Plain text injection]]); [[Liu2024]] (via [[Plain text injection]]); [[OWASP-Top10]] (via [[Resources wasted or DDOS]])
<!-- literature:end -->
