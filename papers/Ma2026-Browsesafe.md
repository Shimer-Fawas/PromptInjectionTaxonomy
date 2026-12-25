---
type: paper
citekey: Ma2026-Browsesafe
title: "BrowseSafe++: Benchmarking Prompt Injection Detection Across Web Contexts, Languages, and Browser Views"
authors: ["Jerry Ma", "Denis Yarats", "Kaiyuan Zhang", "Thomas Li", "Yuetian Chen", "Yuntao Du", "Kyle Polley", "Ninghui Li", "Mark Tenenholtz"]
year: 2026
venue: "CoRR"
doi: "10.48550/arxiv.2610.17457"
arxiv: "2610.17457"
url: "https://doi.org/10.48550/ARXIV.2610.17457"
source_kind: academic
peer_reviewed_heuristic: false
prisma_route: database_search
prisma_record_no: 270
prisma_ai_screen: include
prisma_human_decision: pending
in_references_bib: false
tags: [paper]
---
<!-- literature:start -->
**Ma et al. 2026.** BrowseSafe++: Benchmarking Prompt Injection Detection Across Web Contexts, Languages, and Browser Views. CoRR. arXiv:2610.17457. doi:10.48550/arxiv.2610.17457

**PRISMA AI screen (include):** Benchmark and detectors for prompt injection in web pages for browser agents.

## Abstract (from the PRISMA record)

Browser agents need to make decisions and execute actions on behalf of users while consuming untrusted webpages, creating opportunities for malicious instructions embedded in webpages to redirect legitimate tasks. We introduce BrowseSafe++, which extends BrowseSafe from 14,719 pages to 38,675 pairs of pages. Most of its prompt injections were observed in the wild on production websites. We keep each injection unchanged and rewrite the sensitive parts of the page around it to protect privacy. Each attacked page has a clean copy of the same page as its control. Both are provided as HTML, Markdown, an accessibility tree, and a screenshot. Every pair includes a user task and its expected answer. The benchmark includes twelve types of websites, from news articles to shared documents and forums, with 24 attack types appearing in 18 different locations on a page. We use these paired pages to train BrowseSafe-Guard, two 0.8B-parameter detectors for text and screenshots. Both achieve higher F1 scores than the detector based on frontier models, while keeping false-positive rates on benign pages and inference cost low. BrowseSafe-Adapt revises benchmark injections from browser-agent feedback, and attacks that succeed on only a few percent of tasks when replayed directly reach up to 95.41% success once adapted.

## Supports

| Entity | Kind | Relation | Evidence |
|---|---|---|---|
| [[4 Browser Agent]] | deployment_context | measures | ~ Browser agents need to make decisions and execute actions on behalf of users while consuming untrusted webpages, creating opportunities for malicious instructions embedded in webpages to redirect legitimate tasks. |
<!-- literature:end -->

<!-- user-notes -->
## Notes
