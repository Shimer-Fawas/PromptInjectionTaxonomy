# prisma/ — how the vault connects to the PRISMA review

This folder links the entity vault to the systematic review in `AntijectionPrisma` (the screening project that searches Scopus, arXiv and dblp). Every taxonomy entry and every incident should trace to literature through this folder.

```
AntijectionPrisma/data/screening.csv   1,967 records, abstracts, AI screening votes, human decision columns
        │  read by tools/build_literature.py
        ▼
prisma/grounding_map.csv      entity ──relation──► source      (you edit this)
prisma/incident_papers.csv    incident ─relation─► paper       (you edit this)
prisma/external_sources.csv   papers found outside the database search (verified by hand)
references.bib                verified bibliography shared with the CSUR paper
        │
        ▼  python3 tools/build_literature.py build
papers/<citekey>.md           one note per cited paper, with PRISMA record number and status
<entity>.md  ## Literature    generated table: source, relation, PRISMA status, evidence sentence
incidents/*.md ## Literature  primary source, paper-level link, inherited technique literature
prisma/GROUNDING_REPORT.md    gaps, weak evidence, recall of the search, bib disagreements
prisma/screening_index.csv    every screened record with the vault citekey where it is cited
```

## Where the screening project lives

The script looks for `~/mnt/AntijectionPrisma` (the Cowork mount). Anywhere else, run

```
PRISMA_DIR=/path/to/AntijectionPrisma python3 tools/build_literature.py build
# or
python3 tools/build_literature.py build --prisma /path/to/AntijectionPrisma
```

`python3 tools/build_literature.py snapshot` copies the small PRISMA documents (protocol, search strategy, flow counts, exclusion reasons, checklists, flow diagram) into `prisma/snapshot/` so the vault carries the review's method with it.

## Status of the review (as of 2026-12-09)

| Stage | n |
|---|---|
| Records identified (Scopus 859, arXiv 1,210, dblp 667) | 2,736 |
| Duplicates removed | 769 |
| Unique records | 1,967 |
| Removed by keyword rules before screening | 375 |
| Screened by the AI reviewer (two votes per record) | 1,592 |
| AI `include` | 725 |
| AI `exclude` | 187 |
| AI `likely_exclude` (human to verify) | 318 |
| AI `needs_human` | 362 |
| **Human title/abstract decisions** | **0** |
| Full-text assessed / included | 0 / 0 |

Until a human fills `ta_decision` in `data/screening.csv`, an AI `include` is a proposal. Paper notes therefore carry `prisma_human_decision: pending`. When a person has decided, rerun `build` and the status in every table updates.

`AntijectionPrisma/data/prisma_counts.json` (project root) is an older file that shows only the 1,210 arXiv records. The current counts are in `data/prisma/prisma_counts.json`.

## Two routes into the vault

PRISMA 2020 separates database searching from other methods. The vault uses both.

1. **Database route.** Papers found by the Scopus/arXiv/dblp search. Citekey is generated from the first author, year and a title word, or reuses the `references.bib` key when the paper is already in the bibliography. `prisma_route: database_search`.
2. **Other-methods route.** Papers the search could not return, because the technique is described without the phrases in the query (`prompt injection`, `goal hijacking`, `instruction injection`, `prompt leaking`). Examples are adversarial suffixes, memory and RAG poisoning, multilingual and Base64 jailbreaks, and multi-turn attacks. These come from `references.bib` or `external_sources.csv`. `prisma_route: other_methods`. Record them in the paper's methods section as targeted searches or citation searching, separate from the main flow diagram.

Incidents are a third, grey-literature route: CVE records, vendor advisories and discoverer disclosures. The 134 → 115 → 90 funnel in the paper describes that route and is not part of the 2,736-record flow.

## Grounding statuses

| Status | Meaning |
|---|---|
| `established` | At least one source defines or surveys the category, or two independent empirical sources study it |
| `partial` | One empirical source, or only related work |
| `none_found` | No source recorded. Either no prior literature exists or the mapping has not been done |

A status describes the mapping in `grounding_map.csv`. It does not prove the category is right. Read the quoted sentence in each row. A row marked `~` quotes a sentence that matches the keywords but reads as background.

## Adding to the vault

- **New entity or a new source for one:** add a row to `grounding_map.csv`. Use `rec:<record_no>` for a record in `screening.csv`, `key:<bibkey>` for `references.bib`, `ext:<key>` for `external_sources.csv`. Find candidates with `python3 tools/corpus_search.py "regex" --n 8`.
- **New incident:** add the incident note as usual (`.claude/commands/add-incident.md`), then add a row to `incident_papers.csv` when a paper describes the same event. Otherwise the generated block records that none was found.
- **Paper outside the corpus:** verify title, authors and venue against the publisher or arXiv page, add a line to `external_sources.csv` with the verification noted, then map it.
- Run `python3 tools/build_literature.py build`, then `validate`.

The generated blocks sit between `<!-- literature:start -->` and `<!-- literature:end -->`. Edit the CSV files, never the blocks. Personal notes on a paper go under `<!-- user-notes -->` in `papers/<citekey>.md` and survive rebuilds.
