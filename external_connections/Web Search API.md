---
type: external_connection
aliases:
  - Google Search API
  - Bing API
  - web search
  - Tavily
  - Perplexity API
tags:
  - external-connection
canvas-edges: []
grounding: established
sources: ["[[Greshake2023]]", "[[Pfrommer2024-Ranking]]"]
---

Programmatic interface to a web search engine returning ranked results — titles, snippets, and URLs — in response to a query string. Returned results are untrusted content from the open web.

**Distinct from the browser connections by whether a browser is in the loop.** Results returned to the model as *text* — titles, snippets, URLs — are this connection. Where the agent actually renders and reads a page it navigated to, that is [[Browser Full]]; where it reads a page the user already had open, [[Browser Tab]].

## Agent Operations
- Submit natural language or keyword queries to search engines
- Process returned snippets as factual grounding context
- Follow URLs from results to fetch full page content
- Incorporate search results into generated responses
- Use search results to inform downstream tool calls

## Injection Surface
The search result itself is the attack surface. An attacker who can influence which URLs rank — via SEO manipulation or publishing an attacker-controlled page — can inject content into the agent's context. A snippet or fetched page containing instructions can redirect subsequent agent actions. Unlike [[Browser Full]], this surface delivers text only — no JavaScript execution — but injected text is still processed as context.

## Products
- Google Custom Search API
- Bing Search API
- Tavily
- Exa
- SerpAPI
- Perplexity API
- You.com API

## Deployed Agents
- Perplexity answer engine
- Research and news summarizer agents
- Fact-checking assistants
- LangChain and LlamaIndex agents with a search tool
- OpenAI Assistants with Bing integration
- Any autonomous agent using web search for grounding

<!-- literature:start -->
## Literature

**Grounding:** `established` (2 sources)

| Source | Relation | PRISMA status | Evidence (sentence from the record's abstract) |
|---|---|---|---|
| [[Greshake2023]] | demonstrates | ai_include / human:pending | We show that LLM-Integrated Applications blur the line between data and instructions and reveal several new attack vectors, using Indirect Prompt Injection, that enable adversaries to remotely (i.e., without a direct interface) exploit LLM-integrated ... |
| [[Pfrommer2024-Ranking]] | demonstrates | ai_include / human:pending | This work investigates the impact of prompt injections on the ranking order of sources referenced by conversational search engines. |
<!-- literature:end -->
