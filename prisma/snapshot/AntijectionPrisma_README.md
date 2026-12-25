# Prompt Injection Survey: PRISMA Pipeline

Systematic review of **prompt injection (PI) in LLM systems**. Every step is scripted and logged.

## Where we are

| Stage | n |
|---|---|
| Identified: Scopus 859, arXiv 1,210, DBLP 667 (2022–2026) | 2,736 |
| Duplicates removed (DOI, arXiv ID, title) | −769 |
| Removed by keyword rules | −375 |
| AI-screened (Claude Sonnet, 2 independent votes, 93% agreement) | 1,592 |
| → `include` | 725 |
| → `exclude` (both votes, high confidence) | 187 |
| → `likely_exclude`: **human verifies** | 318 |
| → `needs_human`: **human decides** | 362 |

Flow diagram: `data/prisma/prisma_flow.svg`.

## What was done

- **Search:**
  - **Scopus:** main peer-reviewed source; covers IEEE, ACM, Springer and Elsevier, so those weren't searched separately.
  - **arXiv:** where most PI work appears first.
  - **DBLP:** top security and ML venues. It adds 101 records the other two don't have. Queried via the SPARQL endpoint because the dblp API has a bot check.
  - Queries are in `data/prisma/search_strategy.md`. Missing abstracts came from OpenAlex, Semantic Scholar and Crossref.
- **Exclusion criteria:**
  - **E1** wrong meaning (clinical injection, classic SQL injection)
  - **E2** training-time only
  - **E3** leakage not via injection
  - **E4** PI used only as a tool
  - **E5** non-research items
  - **E6** jailbreak-only
  - **E7** PI mentioned only in passing

  (E0 = no PI phrase at all, i.e. search noise.) Full definitions: `ai_screening/protocol.md`.
- **Keyword pre-screen (`auto_screen.py`):** "excluded until proven included". Rules: `data/prisma/auto_screening_rules.md`.
- **AI screening (`ai_screen.py`):**
  - One Sonnet subagent per batch of 100 records, two votes per record in different random orders.
  - Configuration, inputs and raw outputs are all saved in `ai_screening/`.
  - All 3,184 outputs passed validation.

## To do

1. **Evaluate the AI:** screen `ai_screening/evaluation_sample.csv` (100 records, blinded). Don't open `evaluation_key.csv` until done. Then run `python3 ai_screen.py evaluate`.
2. **Screen** the `likely_exclude` and `needs_human` rows in `data/screening.csv` (fill in `ta_decision` and `ta_exclusion_reason`).
3. **Decide:** only 295 of the 725 includes are peer-reviewed; 430 are arXiv-only. Restrict to peer-reviewed (recommended)?
4. Gold-set recall, Google Scholar snowballing (`data/prisma/manual_counts.json`), full text, PRISMA checklists.

## Re-run

```bash
python3 prisma_search.py merge        # keeps existing decisions
python3 auto_screen.py --audit 20
python3 ai_screen.py apply
python3 prisma_search.py report       # regenerates data/prisma/
```

Paper outputs are in `data/prisma/`: flow diagram, search table (`.tex`), counts, checklists and draft `methods_text.md`.
