#!/usr/bin/env python3
"""Search the PRISMA screening corpus (AntijectionPrisma/data/screening.csv).

Usage:
  python3 tools/corpus_search.py "regex" ["regex" ...] [--n 8] [--all] [--prisma PATH]

Scoring: each regex scores 3 per hit in the title and 1 per hit in the abstract
(capped at 3). Records must be PRISMA candidates (ai_category include or
needs_human) unless --all is given. Output is a ranked candidate list for HUMAN
reading; it does not decide grounding.
"""
import csv, re, sys, os, argparse
csv.field_size_limit(10**8)
DEFAULT = os.environ.get("PRISMA_DIR", os.path.expanduser("~/mnt/AntijectionPrisma"))

def load(prisma=DEFAULT):
    with open(os.path.join(prisma, "data", "screening.csv"), encoding="utf-8") as f:
        return list(csv.DictReader(f))

def rank(rows, pats, include_only=True):
    pats = [re.compile(p, re.I) for p in pats]
    out = []
    for r in rows:
        if include_only and r["ai_category"] not in ("include", "needs_human"):
            continue
        s = 0
        for p in pats:
            s += 3 * min(len(p.findall(r["title"])), 1) + min(len(p.findall(r["abstract"])), 3)
        if s:
            out.append((s, r))
    out.sort(key=lambda x: (-x[0], x[1]["record_no"]))
    return out

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("patterns", nargs="+")
    ap.add_argument("--n", type=int, default=8)
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--prisma", default=DEFAULT)
    a = ap.parse_args()
    for s, r in rank(load(a.prisma), a.patterns, not a.all)[: a.n]:
        print(f"{s:3d} #{r['record_no']:>4} {r['year']} [{(r['ai_category'] or r['auto_label'])[:6]}] {r['title'][:100]} | {r['venue'][:35]}")
