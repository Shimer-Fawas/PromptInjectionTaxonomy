# Draft methods text (edit before use)

**Information sources.** We searched Scopus, arXiv and DBLP; the last search was run on
2026-12-03. Scopus served as the primary peer-reviewed source; IEEE Xplore and the ACM Digital
Library were not searched separately because Scopus indexes their content. arXiv was included
because most prompt-injection research appears there first, and DBLP was added to cover
security and machine-learning venues (e.g., USENIX Security, NDSS, ICLR) whose coverage in
Scopus is incomplete. Google Scholar was used only for forward citation searching.

**Search strategy.** Queries combined prompt-injection terms (prompt injection, prompt
hijacking, goal hijacking, instruction injection, prompt leaking) with model/system terms (LLM,
language model, foundation model, GPT, chatbot, agent, generative AI, artificial intelligence,
AI, multimodal), restricted to 2022-2026. Scopus was searched in titles and
abstracts, arXiv in titles and abstracts via its API, and DBLP in titles via the official
dblp SPARQL endpoint. Full strategies are given in Table~\ref{tab:search-strategy} and the
supplementary material.

**Records and deduplication.** The searches returned 2736 records (Scopus n=859,
arXiv n=1210, DBLP n=667). Duplicates were removed automatically by
matching DOI, arXiv identifier and normalised title, keeping the peer-reviewed version where a
preprint and a published version existed; 769 duplicates were removed, leaving
1967 unique records. Missing abstracts were retrieved from OpenAlex, Semantic Scholar
and Crossref. A keyword-based pre-screen (rules in the supplementary material) applied the
exclusion criteria to titles and abstracts and removed 375 records
(PI mentioned only in passing (E7): 229, no prompt-injection phrase (E0): 65, non-research item (E5): 39, jailbreak-only (E6): 23, leakage not via injection (E3): 14, training-time attack (E2): 5), leaving
1592 records for title/abstract screening. Excluded records could be restored by
reviewers, and a seeded random sample of rule-based exclusions was checked manually to
estimate each rule's precision [report precision from auto_screening_summary.md].

**Selection.** [Describe number of reviewers, independence, pilot screening and agreement
(e.g., Cohen's kappa), and conflict resolution.] 0 records were excluded at
title/abstract screening, 0 full texts were assessed, and 0
studies were included (Figure~\ref{fig:prisma}).
