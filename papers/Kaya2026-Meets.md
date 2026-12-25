---
type: paper
citekey: Kaya2026-Meets
title: "When AI Meets the Web: Prompt Injection Risks in Third-Party AI Chatbot Plugins"
authors: ["Kaya Y.", "Landerer A.", "Pletinckx S.", "Zimmermann M.", "Kruegel C.", "Vigna G."]
year: 2026
venue: "Proceedings - IEEE Symposium on Security and Privacy"
doi: "10.1109/sp63933.2026.00062"
arxiv: "2511.05797"
url: "https://www.scopus.com/pages/publications/105044386521?origin=resultslist"
source_kind: academic
peer_reviewed_heuristic: true
prisma_route: database_search
prisma_record_no: 1268
prisma_ai_screen: include
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Kaya et al. 2026.** When AI Meets the Web: Prompt Injection Risks in Third-Party AI Chatbot Plugins. Proceedings - IEEE Symposium on Security and Privacy. arXiv:2511.05797. doi:10.1109/sp63933.2026.00062

**PRISMA AI screen (include):** Studies prompt injection in chatbot plugins.

## Abstract (from the PRISMA record)

Prompt injection attacks pose a critical threat to large language models (LLMs), with prior work focusing on cutting-edge LLM applications like personal copilots. In contrast, simpler LLM applications, such as customer service chatbots, are widespread on the web, yet their security posture and exposure to such attacks remain poorly understood. These applications often rely on third-party chatbot plugins that act as intermediaries to commercial LLM APIs, offering non-expert website builders intuitive ways to customize chatbot behaviors. To bridge this gap, we present the first large-scale study of 17 third-party chatbot plugins used by over$\mathbf{1 0, 0 0 0}$public websites, uncovering previously unknown prompt injection risks in practice. First, 8 of these plugins (used by 8,000 websites) fail to enforce the integrity of the conversation history transmitted in network requests between the website visitor and the chatbot. This oversight amplifies the impact of direct prompt injection attacks by allowing adversaries to forge conversation histories (including fake system messages), boosting their ability to elicit unintended behavior (e.g., code generation) by$\mathbf{3}-\mathbf{8} \times$. Second, 15 plugins offer tools, such as web-scraping, to enrich the chatbot's context with website-specific content. However, these tools do not distinguish the website's trusted content (e.g., product descriptions) from untrusted, third-party content (e.g., customer reviews), introducing a risk of indirect prompt injection. Notably, we found that$\sim \mathbf{1 3 \%}$of e-commerce websites have already exposed their chatbots to third-party content. We systematically evaluate both vulnerabilities through controlled experiments grounded in real-world observations, focusing on factors such as system prompt design and the underlying LLM. Our findings show that many plugins adopt insecure practices that undermine the built-in LLM safeguards.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[1 Conversational Assistant]] | deployment_context | measures | To bridge this gap, we present the first large-scale study of 17 third-party chatbot plugins used by over$\mathbf{1 0, 0 0 0}$public websites, uncovering previously unknown prompt injection risks in practice. |
<!-- literature:end -->

<!-- user-notes -->
## Notes
