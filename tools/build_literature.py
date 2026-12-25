#!/usr/bin/env python3
"""Link the vault to the PRISMA screening corpus and to the literature.

Subcommands
  build      regenerate papers/, the ## Literature blocks in every entity note,
             prisma/grounding_by_entity.csv, prisma/screening_index.csv and
             prisma/GROUNDING_REPORT.md
  validate   check wikilinks, grounding fields and map references
  snapshot   copy the small PRISMA documents from the screening project

Inputs (all plain files, edit them rather than the generated notes)
  prisma/grounding_map.csv     entity -> source rows (source = rec:<record_no> | key:<bibkey> | ext:<key>)
  prisma/incident_papers.csv   incident -> paper rows
  prisma/external_sources.csv  papers outside the PRISMA corpus and outside references.bib
  references.bib               verified bibliography shared with the paper

Generated text sits between <!-- literature:start --> and <!-- literature:end -->.
Nothing outside those markers is changed, except two frontmatter keys: grounding, sources
(entities) and source_kind (incidents).
"""
import argparse, csv, difflib, glob, os, re, shutil, sys, unicodedata, collections, json
csv.field_size_limit(10**8)

VAULT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PRISMA = os.environ.get("PRISMA_DIR", os.path.expanduser("~/mnt/AntijectionPrisma"))
FOLDERS = {"attack_type": "attack_types", "result": "results", "deployment_context": "deployment_contexts",
           "industry": "Industry", "external_connection": "external_connections",
           "prevention_methodology": "prevention_methodologies", "incident": "incidents"}
START, END = "<!-- literature:start -->", "<!-- literature:end -->"
REL_RANK = {"defines": 0, "surveys": 1, "demonstrates": 2, "measures": 3, "proposes-defence": 4,
            "primary-publication": 0, "corroborates": 5, "contemporaneous": 6, "related": 7}

# ---------------------------------------------------------------- helpers
def fold(s):
    s = re.sub(r"\\['\"`^~=.]\{?(\w)\}?", r"\1", s).replace("\u0131", "i")      # LaTeX accents, dotless i
    return unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()

def norm(s):
    s = fold(s).lower()
    s = re.sub(r"\\[a-z]+|[{}]", "", s)
    return re.sub(r"[^a-z0-9]+", " ", s).strip()

def read(p):
    return open(p, encoding="utf-8").read()

def write(p, t):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w", encoding="utf-8").write(t)

def surname(a):
    a = a.strip()
    m = re.match(r"^(.+?)\s+((?:[A-Z]\.?-?\s?)+)$", a)          # "Dao A." and "Hung K.-H." style
    if m: return m.group(1).split()[-1]
    if "," in a: return a.split(",")[0].strip().split()[-1]
    return a.split()[-1] if a.split() else "Anon"

def trunc(s, n=260):
    s = re.sub(r"\s+", " ", s).strip()
    if len(s) <= n: return s
    return s[:n].rsplit(" ", 1)[0] + " ..."

def esc(s):
    return s.replace("|", "/").replace("\n", " ")

def yq(s):
    return '"' + str(s).replace("\\", "\\\\").replace('"', '\\"') + '"'

# ---------------------------------------------------------------- sources
def parse_bib(path):
    t = read(path); out = {}
    for m in re.finditer(r"@(\w+)\{([^,]+),(.*?)\n\}\s*(?=\n@|\Z)", t, re.S):
        f = {}
        for k, v in re.findall(r"(\w+)\s*=\s*\{((?:[^{}]|\{[^{}]*\})*)\}", m.group(3)):
            f[k.lower()] = re.sub(r"\s+", " ", re.sub(r"[{}]", "", v)).strip()
        f["_key"] = m.group(2).strip(); f["_type"] = m.group(1)
        out[f["_key"]] = f
    return out

def bib_authors(s):
    return [" ".join(reversed([p.strip() for p in a.split(",", 1)])) if "," in a else a.strip()
            for a in s.split(" and ")]

class Src:
    def __init__(self, **k):
        self.__dict__.update(dict(citekey="", title="", authors=[], year="", venue="", doi="", arxiv="", url="",
                                  kind="academic", route="database_search", rec="", ai="", ai_reason="", abstract="",
                                  in_bib=False, note="", peer=False, human="", bib_mismatch=False, mismatch_why="", bib_title="", bib_authors=""))
        self.__dict__.update(k)
        self.supports = []        # (entity_kind, entity, relation, evidence, status)

def load_all(vault, prisma):
    rows = list(csv.DictReader(open(os.path.join(prisma, "data", "screening.csv"), encoding="utf-8")))
    byrec = {r["record_no"]: r for r in rows}
    bib = parse_bib(os.path.join(vault, "references.bib"))
    ext = {r["key"]: r for r in csv.DictReader(open(os.path.join(vault, "prisma", "external_sources.csv"), encoding="utf-8"))}
    # bib -> corpus match
    arx = {r["arxiv_id"]: r for r in rows if r["arxiv_id"]}
    doi = {r["doi"].lower(): r for r in rows if r["doi"]}
    tit = {norm(r["title"]): r for r in rows}
    manual = {}
    mp = os.path.join(vault, "prisma", "bib_corpus_overrides.csv")
    if os.path.exists(mp):
        manual = {r["bibkey"]: r["record_no"] for r in csv.DictReader(open(mp, encoding="utf-8"))}
    bib2rec = {}
    for k, b in bib.items():
        if k in manual: bib2rec[k] = byrec[manual[k]]; continue
        blob = " ".join(b.values())
        a = re.search(r"arXiv:?\s*(\d{4}\.\d{4,5})", blob)
        r = tit.get(norm(b.get("title", ""))) or (arx.get(a.group(1)) if a else None) or doi.get(b.get("doi", "").lower())
        if not r and b.get("title"):
            nt = norm(b["title"])
            best = max(((difflib.SequenceMatcher(None, nt, norm(x["title"])).ratio(), x) for x in rows if x["year"] and abs(int(x["year"]) - int(b.get("year", 0) or 0)) <= 1), key=lambda z: z[0], default=(0, None))
            if best[0] >= 0.88: r = best[1]
        if r: bib2rec[k] = r
    rec2bib = {r["record_no"]: k for k, r in bib2rec.items()}
    return rows, byrec, bib, ext, bib2rec, rec2bib

def make_src(spec, byrec, bib, ext, bib2rec, rec2bib, used_keys):
    kind, val = spec.split(":", 1)
    s = Src()
    if kind == "rec":
        r = byrec[val]; bk = rec2bib.get(val)
        s = from_rec(r, bk, bib.get(bk), used_keys)
    elif kind == "key":
        b = bib[val]
        if val in bib2rec: s = from_rec(bib2rec[val], val, b, used_keys)
        else: s = from_bib(val, b)
    elif kind == "ext":
        e = ext[val]
        s = Src(citekey=val, title=e["title"], authors=[a.strip() for a in e["authors"].split(";")], year=e["year"],
                venue=e["venue"], url=e["url"], kind=e["kind"], route="other_methods", note=e["verification"],
                doi=(re.search(r"doi:(\S+)", e["identifier"]) or [0, ""])[1].rstrip(";"),
                arxiv=(re.search(r"arXiv:([\d.]+)", e["identifier"]) or [0, ""])[1], peer=False)
    return s

def from_rec(r, bibkey, b, used):
    auth = [a.strip() for a in r["authors"].split(";") if a.strip()]
    if bibkey: key = bibkey
    else:
        tw = next((w for w in re.findall(r"[A-Za-z]{4,}", fold(r["title"])) if w.lower() not in
                   {"toward", "towards", "from", "with", "against", "when", "what", "this", "that", "large", "language", "models", "model", "prompt", "injection", "combining", "hidden", "systematic", "understanding", "analysis", "evaluating", "securing", "defending", "preventing", "attacks", "attack", "vulnerabilities", "security", "secure", "against", "agents", "agentic", "empirical", "study", "benchmark", "framework", "towards", "beyond", "using", "based", "through", "into", "your", "real"}), "Paper")
        key = f"{fold(surname(auth[0])) if auth else 'Anon'}{r['year']}-{tw.capitalize()}"
        key = re.sub(r"[^A-Za-z0-9\-]", "", key)
        base, i = key, 2
        while key in used and used[key] != r["record_no"]: key = f"{base}{i}"; i += 1
    used[key] = r["record_no"]
    venue = r["venue"]; peer = not re.search(r"corr|arxiv", venue, re.I) and "preprint" not in r["doc_type"].lower()
    s = Src(citekey=key, title=r["title"], authors=auth, year=r["year"], venue=venue, doi=r["doi"], arxiv=r["arxiv_id"],
            url=r["url"], rec=r["record_no"], ai=r["ai_category"], ai_reason=r["ai_reason"], abstract=r["abstract"],
            in_bib=bool(bibkey), peer=peer, human=r["ta_decision"])
    if b is not None and b.get("title"):
        ratio = difflib.SequenceMatcher(None, norm(b["title"]), norm(r["title"])).ratio()
        bset = {fold(surname(x)).lower() for x in bib_authors(b.get("author", ""))} if b.get("author") else set()
        cset = {fold(surname(x)).lower() for x in auth}
        diff = (bset ^ cset) if bset and cset else set()
        s.bib_mismatch = ratio < 0.9 or bool(diff)
        s.mismatch_why = ("title differs" if ratio < 0.9 else "") + ("; " if ratio < 0.9 and diff else "") + (f"author surnames differ ({', '.join(sorted(diff))})" if diff else "")
        s.bib_title = b["title"]; s.bib_authors = b.get("author", "")
    return s

def from_bib(key, b):
    blob = " ".join(b.values())
    a = re.search(r"arXiv:?\s*(\d{4}\.\d{4,5})", blob)
    kind = "standard" if b["_type"] == "techreport" or re.search(r"OWASP|ATLAS|NIST|AI Act", b.get("title", "") + b.get("author", "")) else "academic"
    venue = b.get("booktitle") or b.get("journal") or b.get("howpublished") or b.get("institution") or ""
    return Src(citekey=key, title=b.get("title", ""), authors=bib_authors(b.get("author", "")), year=b.get("year", ""),
               venue=venue, doi=b.get("doi", ""), arxiv=a.group(1) if a else "", url=b.get("url", ""), kind=kind,
               route="other_methods", in_bib=True, note="In references.bib (verified against a primary source in the August 2026 revision). Not in the PRISMA screening corpus (search window 2022-2026 and phrase-based query).", peer=False)

# ---------------------------------------------------------------- evidence
CONTRIB = re.compile(r"\b(we (show|propose|present|introduce|demonstrate|study|find|evaluate|investigate|develop|design|identify|analy[sz]e|benchmark|conduct|measure)|this (paper|work|study|article)|our (results|findings|experiments|study|analysis)|results (show|indicate|reveal))\b", re.I)
def evidence(abstract, rx):
    """Pick the abstract sentence that best supports the relation.
    status: contribution (a sentence that states what the paper does and matches the keywords),
            keyword-only (matches the keywords but reads as background), no-match, no-abstract."""
    if not abstract: return "", "no-abstract"
    sents = [s for s in re.split(r"(?<=[.!?])\s+", abstract.replace("\n", " ")) if len(s) > 25]
    alts = [a for a in (rx or "").split("|") if a] or ["prompt injection", "injection"]
    best = (0, "", "no-match")
    for s in sents:
        n = sum(1 for a in alts if re.search(a, s, re.I)) if alts else 0
        if not n: continue
        c = bool(CONTRIB.search(s))
        score = n + (3 if c else 0)
        if score > best[0]: best = (score, s, "contribution" if c else "keyword-only")
    if best[1]: return trunc(best[1]), best[2]
    return "", "no-match"

# ---------------------------------------------------------------- frontmatter
def split_fm(t):
    m = re.match(r"^---\n(.*?)\n---\n?", t, re.S)
    return (m.group(1), t[m.end():]) if m else ("", t)

def set_fm(fm, **kv):
    for k in kv: fm = re.sub(rf"^{k}:.*\n?", "", fm + "\n", flags=re.M).rstrip("\n")
    for k, v in kv.items(): fm += f"\n{k}: {v}"
    return fm.strip("\n")

def put_block(path, kv, block):
    t = read(path); fm, body = split_fm(t)
    fm = set_fm(fm, **kv)
    body = re.sub(rf"\n*{re.escape(START)}.*?{re.escape(END)}\n*", "\n", body, flags=re.S).rstrip() + "\n\n" + START + "\n" + block.strip() + "\n" + END + "\n"
    write(path, f"---\n{fm}\n---\n{body}")

# ---------------------------------------------------------------- source kind (domain heuristic)
PRESS = ("theguardian.com", "theregister.com", "cybernews.com", "x.com", "twitter.com", "bleepingcomputer", "wired.com", "theverge")
VENDOR = ("microsoft.com", "openai.com", "blog.google", "brave.com", "anthropic.com", "aws.amazon.com", "github.blog")
def source_kind(url):
    u = url.lower()
    if "arxiv.org" in u or "usenix.org" in u or "dl.acm.org" in u or "aclanthology" in u or "ieee" in u: return "academic_preprint_or_paper"
    if "nvd.nist.gov" in u or "cve.org" in u or "kb.cert.org" in u or "github.com/advisories" in u or "osv.dev" in u: return "cve_or_advisory_record"
    if any(p in u for p in PRESS): return "press_or_social"
    if any(v in u for v in VENDOR): return "vendor_publication"
    if "github.com" in u: return "repository_or_issue"
    return "discoverer_or_security_vendor_research"

# ---------------------------------------------------------------- build
def cite_short(s):
    a = s.authors
    n = fold(surname(a[0])) if a else "Anon"
    return f"{n} et al. {s.year}" if len(a) > 2 else (f"{n} and {fold(surname(a[1]))} {s.year}" if len(a) == 2 else f"{n} {s.year}")

def status_of(rows):
    rels = [r[2] for r in rows]
    if not rels: return "none_found"
    strong = [x for x in rels if x in ("defines", "surveys", "primary-publication")]
    emp = {r[3].citekey for r in rows if r[2] in ("demonstrates", "measures", "proposes-defence")}
    if strong or len(emp) >= 2: return "established"
    return "partial"

def build(a):
    rows, byrec, bib, ext, bib2rec, rec2bib = load_all(VAULT, PRISMA)
    used = {}
    srcs = {}
    def get(spec):
        if spec not in srcs: srcs[spec] = make_src(spec, byrec, bib, ext, bib2rec, rec2bib, used)
        s = srcs[spec]
        return s
    # canonical object per citekey
    bykey = {}
    def canon(spec):
        s = get(spec)
        if s.citekey in bykey: return bykey[s.citekey]
        bykey[s.citekey] = s; return s
    ent_rows = collections.defaultdict(list)
    for r in csv.DictReader(open(os.path.join(VAULT, "prisma", "grounding_map.csv"), encoding="utf-8")):
        s = canon(r["source"]); ev, st = evidence(s.abstract, r["evidence_regex"])
        if st == "no-abstract": ev = "(abstract not ingested; relation rests on the verified title and record)"
        ent_rows[(r["entity_kind"], r["entity"])].append((r["entity_kind"], r["entity"], r["relation"], s, ev, st))
        s.supports.append((r["entity_kind"], r["entity"], r["relation"], ev, st))
    # incident paper links
    inc_rows = collections.defaultdict(list)
    ip = os.path.join(VAULT, "prisma", "incident_papers.csv")
    stems = [os.path.basename(x)[:-3] for x in glob.glob(os.path.join(VAULT, "incidents", "*.md"))]
    for r in csv.DictReader(open(ip, encoding="utf-8")):
        nf = lambda z: unicodedata.normalize("NFC", z)
        hit = [x for x in stems if nf(x) == nf(r["incident"])] or [x for x in stems if nf(x).startswith(nf(r["incident"]))]
        if len(hit) != 1: sys.exit(f"incident_papers.csv: cannot resolve {r['incident']!r} -> {hit}")
        inc = hit[0]
        s = canon(r["source"]); ev, st = evidence(s.abstract, r["evidence_regex"])
        inc_rows[inc].append((r["relation"], s, ev, st, r["note"]))
        s.supports.append(("incident", inc, r["relation"], ev, st))
    # entity notes
    report = []
    for kind, folder in FOLDERS.items():
        if kind == "incident": continue
        for f in sorted(glob.glob(os.path.join(VAULT, folder, "*.md"))):
            name = os.path.basename(f)[:-3]
            rs = sorted(ent_rows.get((kind, name), []), key=lambda x: REL_RANK[x[2]])
            st = status_of(rs)
            keys = []
            for x in rs:
                if x[3].citekey not in keys: keys.append(x[3].citekey)
            lines = [f"## Literature", "", f"**Grounding:** `{st}`" + (f" ({len(keys)} sources)" if keys else ""), ""]
            if rs:
                lines += ["| Source | Relation | PRISMA status | Evidence (sentence from the record's abstract) |", "|---|---|---|---|"]
                for _, _, rel, s, ev, es in rs:
                    ps = f"{'ai_' + s.ai if s.ai else 'other_methods'}" + (f" / human:{s.human}" if s.human else " / human:pending") if s.rec else "other_methods"
                    lines.append(f"| [[{s.citekey}]] | {rel} | {ps} | {('~ ' if es == 'keyword-only' else '') + esc(ev) if ev else '—'} |")
            else:
                lines.append("No source recorded. Either the category has no prior definition in the corpus, or the mapping has not been done. See `prisma/GROUNDING_REPORT.md`.")
            put_block(f, {"grounding": st, "sources": "[" + ", ".join(yq(f"[[{k}]]") for k in keys) + "]"}, "\n".join(lines))
            report.append((kind, name, st, len(keys), sum(1 for x in rs if x[2] in ("defines", "surveys")), sum(1 for x in rs if x[3].peer), sum(1 for x in rs if x[5] in ("no-match", "keyword-only"))))
    # incidents
    entity_defs = collections.defaultdict(list)
    for (k, n), rs in ent_rows.items():
        for x in rs:
            if x[2] == "defines": entity_defs[(k, n)].append(x[3])
    inc_rep = []
    for f in sorted(glob.glob(os.path.join(VAULT, "incidents", "*.md"))):
        name = os.path.basename(f)[:-3]; t = read(f); fm, body = split_fm(t)
        src = (re.search(r"^source:\s*\"?([^\"\n]+)", fm, re.M) or [0, ""])[1].strip()
        sk = source_kind(src)
        links = {}
        for sec, k in (("Attack Types Used", "attack_type"), ("Results", "result")):
            m = re.search(rf"^##\s+{sec}\s*\n(.*?)(?=^##\s|\Z)", re.sub(rf"\n*{re.escape(START)}.*?{re.escape(END)}", "", body, flags=re.S), re.S | re.M)
            links[k] = re.findall(r"\[\[([^\]|#]+)", m.group(1)) if m else []
        lines = ["## Literature", "", f"- **Primary source:** {src} (`{sk}`, domain heuristic)"]
        direct = sorted(inc_rows.get(name, []), key=lambda x: REL_RANK[x[0]])
        for rel, s, ev, es, note in direct:
            lines.append(f"- **Paper-level link ({rel}):** [[{s.citekey}]] — {s.title}." + (f". {note}" if note else "") + (f" Evidence{' (keyword match only)' if es == 'keyword-only' else ''}: \"{ev}\"" if ev else ""))
        if not direct: lines.append("- **Paper-level link:** none in the PRISMA corpus or `references.bib`. The incident rests on the primary source above.")
        inh = []
        for k in ("attack_type", "result"):
            for ent in links[k]:
                for s in entity_defs.get((k, ent), [])[:2]:
                    inh.append(f"[[{s.citekey}]] (via [[{ent}]])")
        if inh: lines.append("- **Technique and outcome literature (inherited from the linked entities):** " + "; ".join(dict.fromkeys(inh)))
        put_block(f, {"source_kind": sk}, "\n".join(lines))
        inc_rep.append((name, sk, len(direct), len(inh)))
    # paper notes
    pdir = os.path.join(VAULT, "papers"); os.makedirs(pdir, exist_ok=True)
    existing = {os.path.basename(p)[:-3] for p in glob.glob(os.path.join(pdir, "*.md"))}
    for stale in existing - set(bykey):
        sp = os.path.join(pdir, stale + ".md")
        m = re.search(r"<!-- user-notes -->\s*(?:## Notes)?\s*(.*)$", read(sp), re.S)
        if m is not None and not m.group(1).strip():
            os.makedirs(os.path.join(pdir, ".stale"), exist_ok=True)
            shutil.move(sp, os.path.join(pdir, ".stale", stale + ".md"))   # moved, never deleted
    for k, s in sorted(bykey.items()):
        fm = ["type: paper", f"citekey: {s.citekey}", f"title: {yq(s.title)}", "authors: [" + ", ".join(yq(x) for x in s.authors) + "]",
              f"year: {s.year}", f"venue: {yq(s.venue)}", f"doi: {yq(s.doi)}", f"arxiv: {yq(s.arxiv)}", f"url: {yq(s.url)}",
              f"source_kind: {s.kind}", f"peer_reviewed_heuristic: {str(s.peer).lower()}", f"prisma_route: {s.route}",
              f"prisma_record_no: {s.rec or yq('')}", f"prisma_ai_screen: {s.ai or yq('')}",
              f"prisma_human_decision: {s.human or 'pending'}", f"in_references_bib: {str(s.in_bib).lower()}"] + ([f"bib_disagrees_with_corpus: true"] if s.bib_mismatch else []) + ["tags: [paper]"]
        sup = ["## Supports", "", "| Entity | Kind | Relation | Evidence |", "|---|---|---|---|"]
        for ek, en, rel, ev, es in sorted(s.supports, key=lambda x: (x[0], x[1])):
            sup.append(f"| [[{en}]] | {ek} | {rel} | {('~ ' if es == 'keyword-only' else '') + esc(ev) if ev else '—'} |")
        parts = [f"**{cite_short(s)}.** {s.title}. {s.venue}." + (f" arXiv:{s.arxiv}." if s.arxiv else "") + (f" doi:{s.doi}" if s.doi else "")]
        if s.ai_reason: parts.append(f"\n**PRISMA AI screen ({s.ai}):** {s.ai_reason}")
        if s.note: parts.append(f"\n**Provenance:** {s.note}")
        if s.abstract: parts.append("\n## Abstract (from the PRISMA record)\n\n" + s.abstract.strip())
        parts.append("\n" + "\n".join(sup))
        p = os.path.join(pdir, s.citekey + ".md")
        user = ""
        if os.path.exists(p):
            m = re.search(r"<!-- user-notes -->(.*)$", read(p), re.S)
            if m: user = m.group(1)
        write(p, "---\n" + "\n".join(fm) + "\n---\n" + START + "\n" + "\n".join(parts) + "\n" + END + "\n\n<!-- user-notes -->" + (user if user else "\n## Notes\n"))
    # reports
    out = os.path.join(VAULT, "prisma")
    with open(os.path.join(out, "grounding_by_entity.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh); w.writerow(["entity_kind", "entity", "grounding", "n_sources", "n_defining", "n_peer_reviewed_rows", "rows_without_abstract_evidence"]); w.writerows(report)
    with open(os.path.join(out, "incident_sources.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh); w.writerow(["incident", "source_kind", "paper_level_links", "inherited_papers"]); w.writerows(inc_rep)
    cited = collections.defaultdict(list)
    for k, s in bykey.items():
        if s.rec: cited[s.rec].append(k)
    with open(os.path.join(out, "screening_index.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh); w.writerow(["record_no", "title", "authors", "year", "venue", "doi", "arxiv_id", "found_in", "auto_label", "ai_category", "ta_decision", "ft_decision", "vault_citekey"])
        for r in rows: w.writerow([r["record_no"], r["title"], r["authors"], r["year"], r["venue"], r["doi"], r["arxiv_id"], r["found_in"], r["auto_label"], r["ai_category"], r["ta_decision"], r["ft_decision"], ";".join(cited.get(r["record_no"], []))])
    gold = []
    for k, b in bib.items():
        if k.startswith("CVE-") or b["_type"] in ("techreport", "book") or k in ("Feinstein1990", "Passonneau2006", "ZombAIs", "ShadowLeak", "CamoLeak-Legit", "Unit42-2026"): continue
        r = bib2rec.get(k)
        gold.append((k, b.get("year", ""), b.get("title", "")[:80], (r["ai_category"] or r["auto_label"]) if r else "NOT IN CORPUS"))
    mism = [(k, s.bib_title, s.title, s.bib_authors, "; ".join(s.authors), s.mismatch_why) for k, s in bykey.items() if s.bib_mismatch]
    write_report(out, report, inc_rep, bykey, rows, gold, mism)
    # entity index (papers section)
    ix = os.path.join(VAULT, "_entity_index.md")
    if os.path.exists(ix):
        t = read(ix); t = re.sub(r"\n*<!-- papers:start -->.*?<!-- papers:end -->\n*", "\n", t, flags=re.S).rstrip() + "\n"
        tbl = ["", "<!-- papers:start -->", "## papers", "", "| File | Description |", "|---|---|"]
        for k, s in sorted(bykey.items()): tbl.append(f"| `{k}` | {esc(trunc(s.title, 110))} ({s.year}). |")
        tbl.append("<!-- papers:end -->")
        write(ix, t + "\n".join(tbl) + "\n")
    print(f"papers={len(bykey)} entities={len(report)} incidents={len(inc_rep)}")

def write_report(out, report, inc_rep, bykey, rows, gold, mism):
    c = collections.Counter((k, st) for k, _, st, *_ in report)
    kinds = [k for k in FOLDERS if k != "incident"]
    L = ["# Grounding report", "", "Generated by `tools/build_literature.py build`. Do not edit; edit the CSV inputs and rebuild.", "",
         "## Entity grounding", "", "| Kind | established | partial | none_found | total |", "|---|---|---|---|---|"]
    for k in kinds:
        e, p, n = c[(k, "established")], c[(k, "partial")], c[(k, "none_found")]
        L.append(f"| {k} | {e} | {p} | {n} | {e + p + n} |")
    L += ["", "`established` = at least one source that defines or surveys the category, or two independent empirical sources. `partial` = one empirical source or only related work. `none_found` = nothing recorded.", ""]
    for st in ("none_found", "partial"):
        L += [f"### {st}", ""]
        for k, n, s, *_ in report:
            if s == st: L.append(f"- {k}: [[{n}]]")
        L.append("")
    L += ["## Incidents", "", "| Primary source kind | n |", "|---|---|"]
    for sk, n in collections.Counter(x[1] for x in inc_rep).most_common(): L.append(f"| {sk} | {n} |")
    _rank = ["primary-publication", "corroborates", "contemporaneous", "related"]
    _best = collections.Counter(); _none = 0
    for _f in glob.glob(os.path.join(VAULT, FOLDERS["incident"], "*.md")):
        _m = re.search(r"## Literature(.*?)<!-- literature:end -->", read(_f), re.S)
        _rels = re.findall(r"\*\*Paper-level link \(([a-z-]+)\)", _m.group(1)) if _m else []
        if _rels: _best[min(_rels, key=lambda r: _rank.index(r) if r in _rank else 9)] += 1
        else: _none += 1
    L += ["", f"Incidents with any paper-level link: {sum(1 for x in inc_rep if x[2])} of {len(inc_rep)}. The strongest link per incident is a paper about the incident itself (primary-publication {_best['primary-publication']}), an independent measurement of the same phenomenon (corroborates {_best['corroborates']}), a near-simultaneous independent finding (contemporaneous {_best['contemporaneous']}), or only a study of the same attack class or product family (related {_best['related']}). No link: {_none}. A `related` link supports the class, not the event.", "",
          "Incidents whose primary source is press or social media (outside the vault's own source policy in `.claude/commands/add-incident.md`):", ""]
    for n, sk, *_ in inc_rep:
        if sk == "press_or_social": L.append(f"- [[{n}]]")
    L += ["", "## Evidence quality of the mapping", ""]
    tot = sum(r[6] for r in report)
    L.append(f"- Map rows whose evidence is weak: {tot}. A row marked `~` quotes a sentence that matches the keywords but reads as background rather than as the paper's own contribution. A row with `—` found no matching sentence. Both keep the relation and need a human check against the full text.")
    c2 = collections.Counter(s.ai or "other_methods" for s in bykey.values())
    L += ["", "## Papers cited by the vault", "", "| PRISMA AI screen | n |", "|---|---|"] + [f"| {a} | {b} |" for a, b in c2.most_common()]
    L += ["", "## references.bib entries that disagree with the PRISMA record", "",
          "Corpus metadata comes from Scopus, dblp or arXiv. A disagreement in title or first author means one of the two is wrong. Check each against the publisher page before the next submission.", ""]
    for k, bt, ct, ba, ca, why in mism:
        L += [f"- **{k}** ({why})", f"  - bib title: {bt}", f"  - corpus title: {ct}", f"  - bib authors: {ba}", f"  - corpus authors: {ca}"]
    if not mism: L.append("None.")
    inn = sum(1 for g in gold if g[3] != "NOT IN CORPUS")
    L += ["", "## Gold-set recall of the PRISMA search", "",
          f"`references.bib` holds {len(gold)} papers and methods references that are not CVE records or standards. {inn} of them are in the screening corpus; {len(gold) - inn} are not. The missing ones are listed below. Many of them describe a technique without the phrases in the search string (`prompt injection`, `goal hijacking`, `instruction injection`, `prompt leaking`), so the query under-retrieves the literature that defines several taxonomy entries.", "",
          "| Key | Year | Title | Corpus status |", "|---|---|---|---|"]
    L += [f"| {g[0]} | {g[1]} | {esc(g[2])} | {g[3]} |" for g in sorted(gold, key=lambda g: (g[3] != "NOT IN CORPUS", g[0]))]
    L += ["", f"Human title/abstract decisions recorded in the screening file: {sum(1 for r in rows if r['ta_decision'])} of {len(rows)}. Until these exist, every `ai_include` is a proposal, not a PRISMA inclusion."]
    write(os.path.join(out, "GROUNDING_REPORT.md"), "\n".join(L) + "\n")

# ---------------------------------------------------------------- validate
def validate(a):
    names = {os.path.basename(p)[:-3] for p in glob.glob(os.path.join(VAULT, "**", "*.md"), recursive=True)}
    bad = []; missing = []
    for p in glob.glob(os.path.join(VAULT, "**", "*.md"), recursive=True):
        rel = os.path.relpath(p, VAULT)
        if rel.startswith((".", "_templates", "Evaluation", "ACM_CSUR", "Response", "Comments", "full_report", "References.md", "Labeling")): continue
        t = read(p)
        gen = "\n".join(re.findall(rf"{re.escape(START)}(.*?){re.escape(END)}", t, re.S))
        for l in re.findall(r"\[\[([^\]|#]+)", gen):
            if l.strip() not in names: bad.append((rel, l))
    for kind, folder in FOLDERS.items():
        for f in glob.glob(os.path.join(VAULT, folder, "*.md")):
            fm, _ = split_fm(read(f))
            if kind != "incident" and not re.search(r"^grounding:", fm, re.M): missing.append(os.path.relpath(f, VAULT))
            if kind == "incident" and not re.search(r"^source_kind:", fm, re.M): missing.append(os.path.relpath(f, VAULT))
    print("unresolved wikilinks:", len(bad)); [print("  ", x) for x in bad[:40]]
    print("entities without generated fields:", len(missing)); [print("  ", x) for x in missing[:20]]
    return 1 if bad or missing else 0

def snapshot(a):
    src = os.path.join(PRISMA, "data", "prisma"); dst = os.path.join(VAULT, "prisma", "snapshot")
    os.makedirs(dst, exist_ok=True)
    for f in ("flow_counts.md", "exclusion_reasons.md", "search_strategy.md", "methods_text.md", "prisma_flow.svg", "auto_screening_rules.md",
              "prisma2020_checklist.csv", "prisma_s_checklist.csv", "source_overlap.md", "records_by_year.md"):
        if os.path.exists(os.path.join(src, f)): shutil.copy2(os.path.join(src, f), dst)
    shutil.copy2(os.path.join(PRISMA, "ai_screening", "protocol.md"), dst)
    shutil.copy2(os.path.join(PRISMA, "README.md"), os.path.join(dst, "AntijectionPrisma_README.md"))
    print("snapshot ->", dst)

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("cmd", choices=["build", "validate", "snapshot"])
    ap.add_argument("--prisma"); a = ap.parse_args()
    if a.prisma: PRISMA = a.prisma
    sys.exit({"build": build, "validate": validate, "snapshot": snapshot}[a.cmd](a) or 0)
