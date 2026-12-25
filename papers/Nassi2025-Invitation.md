---
type: paper
citekey: Nassi2025-Invitation
title: "Invitation Is All You Need! Promptware Attacks Against LLM-Powered Assistants in Production Are Practical and Dangerous"
authors: ["Ben Nassi", "Stav Cohen", "Or Yair"]
year: 2025
venue: "arXiv"
doi: "10.48550/arxiv.2508.12175"
arxiv: "2508.12175"
url: "http://arxiv.org/abs/2508.12175v1"
source_kind: academic
peer_reviewed_heuristic: false
prisma_route: database_search
prisma_record_no: 1533
prisma_ai_screen: include
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Nassi et al. 2025.** Invitation Is All You Need! Promptware Attacks Against LLM-Powered Assistants in Production Are Practical and Dangerous. arXiv. arXiv:2508.12175. doi:10.48550/arxiv.2508.12175

**PRISMA AI screen (include):** Indirect prompt injection attacks on Gemini assistants.

## Abstract (from the PRISMA record)

The growing integration of LLMs into applications has introduced new security risks, notably known as Promptware - maliciously engineered prompts designed to manipulate LLMs to compromise the CIA triad of these applications. While prior research warned about a potential shift in the threat landscape for LLM-powered applications, the risk posed by Promptware is frequently perceived as low. In this paper, we investigate the risk Promptware poses to users of Gemini-powered assistants (web application, mobile application, and Google Assistant). We propose a novel Threat Analysis and Risk Assessment (TARA) framework to assess Promptware risks for end users. Our analysis focuses on a new variant of Promptware called Targeted Promptware Attacks, which leverage indirect prompt injection via common user interactions such as emails, calendar invitations, and shared documents. We demonstrate 14 attack scenarios applied against Gemini-powered assistants across five identified threat classes: Short-term Context Poisoning, Permanent Memory Poisoning, Tool Misuse, Automatic Agent Invocation, and Automatic App Invocation. These attacks highlight both digital and physical consequences, including spamming, phishing, disinformation campaigns, data exfiltration, unapproved user video streaming, and control of home automation devices. We reveal Promptware's potential for on-device lateral movement, escaping the boundaries of the LLM-powered application, to trigger malicious actions using a device's applications. Our TARA reveals that 73% of the analyzed threats pose High-Critical risk to end users. We discuss mitigations and reassess the risk (in response to deployed mitigations) and show that the risk could be reduced significantly to Very Low-Medium. We disclosed our findings to Google, which deployed dedicated mitigations.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[Calendar and Scheduling API]] | external_connection | demonstrates | In this paper, we investigate the risk Promptware poses to users of Gemini-powered assistants (web application, mobile application, and Google Assistant). |
| [[Google Gemini Calendar Privacy Bypass — Private Meeting Data Exfiltration via Malicious Invite]] | incident | related | In this paper, we investigate the risk Promptware poses to users of Gemini-powered assistants (web application, mobile application, and Google Assistant). |
| [[Invitation Is All You Need — Gemini Promptware via Calendar and Email Injection]] | incident | primary-publication | In this paper, we investigate the risk Promptware poses to users of Gemini-powered assistants (web application, mobile application, and Google Assistant). |
| [[Consumer Electronics and Support]] | industry | demonstrates | In this paper, we investigate the risk Promptware poses to users of Gemini-powered assistants (web application, mobile application, and Google Assistant). |
<!-- literature:end -->

<!-- user-notes -->
## Notes
