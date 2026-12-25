# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working in this vault.

## What this vault is

An Obsidian knowledge base for prompt injection (PI) research. It maps the threat landscape of LLM systems: deployment contexts, attack techniques, real-world incidents, and their observable consequences.

## Vault structure and entity taxonomy

`Vault Entity Definitions.md` is the authoritative source for every entity type. Read it before adding or modifying entries. The entity types and their folders (plus `papers/`, the literature layer described below):

| Folder | What it represents |
|---|---|
| `meta_categories/` | The 4 broadest deployment contexts (fixed set, do not add new ones) |
| `deployment_contexts/` | The 6 capability / attack-surface classes (what the deployment *does*) |
| `Industry/` | The sector a deployment *serves* (the vertical axis; orthogonal to deployment_contexts) |
| `external_connections/` | Technology classes that data flows through (not products, not business functions) |
| `attack_types/` | The *how* of an attack — distinct techniques a detector would need separate logic to catch |
| `results/` | Observable system-level outcomes after a successful attack |
| `incidents/` | Documented real-world events with credible sources |

## Critical classification rules

**attack_types**: Must not be delivery channels ("email injection" is not an attack type) or outcomes ("data exfiltration" is not an attack type). Two attack types deserve separate entries only if a detector trained on one would miss the other.

**results**: Must be observable state changes, not attacker motivations ("financial gain") or technique descriptions ("prompt injected successfully"). Two results deserve separate entries only if they trigger *different* incident response procedures.

**external_connections**: One entry per technology class. "PostgreSQL" is an alias for "SQL Database", not a separate entry. "Invoice processing" is a business function, not an external connection.

**deployment_contexts**: A flat set of **6 capability / attack-surface classes** (`1`–`6`), not business verticals — a "legal chatbot" is `1 Conversational Assistant` with domain knowledge, not a new class. When a deployment fits two classes, assign the highest-capability/blast-radius one. Meta_categories are deprecated; there is no `parent`.

**Industry**: The business **sector a deployment serves** — the vertical axis, orthogonal to deployment_contexts (capability). Extensible set (currently 13), with `Cross-Industry` as the default for general-purpose products with no single vertical. An incident carries exactly one via a `## Industry` section. Do NOT split a sector by capability (a bank's chatbot and a bank's coding agent are both `Financial Services`).

**incidents**: Require credible documentation (CVE, security research paper, vendor advisory, conference demo). Hypotheticals belong in `attack_types`, not here.

## File format

All files use YAML frontmatter. Use `[[WikiLink]]` syntax for all cross-references between entities — never plain text names. Templates for each entity type are in `_templates/`.

### Frontmatter fields by type

- `attack_type`: `type`, `category` (instruction-manipulation|encoding-evasion|persistence-propagation), `aliases`, `tags`. **No `vector`** — `vector` is a per-incident field, never a property of a technique, so an attack_type must not assert one in frontmatter or in `tags`.
- `deployment_context`: `type`, `false_positive_sensitivity` (low|medium|high), `aliases`, `tags` (no `parent` — meta_categories are deprecated; the 6 classes are flat)
- `industry`: `type`, `aliases`, `tags`
- `external_connection`: `type`, `aliases`, `tags`
- `incident`: `type`, `date` (YYYY-MM), `cve`, `vector` (direct|indirect), `evidence_type` (in_the_wild|disclosure|research), `source`, `tags`
- `result`: `type`, `tags`
- `paper`: `type`, `citekey`, `title`, `authors`, `year`, `venue`, `doi`, `arxiv`, `url`, `source_kind`, `prisma_route`, `prisma_record_no`, `prisma_ai_screen`, `prisma_human_decision`, `in_references_bib`. **Generated** by `tools/build_literature.py`; do not hand-create.

Every entity note also carries two generated fields: `grounding` (`established | partial | none_found`) and `sources` (wikilinks to `papers/`). Every incident carries `source_kind`.

## Obsidian plugins in use

- **Dataview** — queries across frontmatter fields
- **Breadcrumbs** — navigates parent/child relationships defined in frontmatter
- **Juggl** — graph visualization of entity relationships

When adding entries, correct frontmatter types and wikilinks matter for these plugins to work.

## Development

`package.json` in this directory lists `gray-matter` as a dependency (frontmatter parsing). There are no build or test commands configured.

## Literature layer (PRISMA link)

The vault is connected to the systematic review in `AntijectionPrisma` (path in `prisma/README.md`). The rule is that no category, incident or other entry stands without a traceable source.

- **Inputs you edit:** `prisma/grounding_map.csv` (entity → source), `prisma/incident_papers.csv` (incident → paper), `prisma/external_sources.csv` (papers outside the database search), `references.bib`.
- **Outputs you do not edit:** `papers/*.md`, every `## Literature` block (between `<!-- literature:start -->` and `<!-- literature:end -->`), the `grounding`, `sources` and `source_kind` fields, `prisma/GROUNDING_REPORT.md`.
- **Rebuild:** `python3 tools/build_literature.py build`, then `validate`. Find candidate papers with `python3 tools/corpus_search.py "regex"`.
- **Never cite from memory.** A source must come from the screening corpus, from `references.bib`, or from `external_sources.csv` with its verification noted (title, authors and venue read from the arXiv, publisher or dblp page).
- **`grounding: none_found` is a finding, not a gap to paper over.** If no prior literature defines a category, say so in the paper and treat the category as a contribution.
- **Blind labeling:** the `## Literature` block of an incident names attack types and results through inherited links. Strip it, together with `## Attack Types Used`, `## Results`, `## Deployment Context`, `## Industry`, `## External Connections` and `## Prevention Methodologies`, from any body shown to raters.
- **PRISMA status:** `prisma_human_decision: pending` means no person has decided yet. Do not describe a paper as PRISMA-included until the human column in `data/screening.csv` says so.
