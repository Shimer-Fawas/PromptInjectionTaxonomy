#!/usr/bin/env python3
"""Compute real Krippendorff's alpha (nominal + MASI) between the two human
raters (classification-sh vs classification-su) over the 25 matched incidents.
Two-rater, complete-data case: alpha = 1 - Do/De, where
  Do = mean within-unit distance across the n units
  De = mean pairwise distance across all C(2n,2) pairs of the pooled 2n values
This is the standard reduction of Krippendorff's alpha for m=2 raters, no missing data.
"""
import re, os, glob, itertools, random, statistics

SH_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "classification-sh")
SU_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "classification-su")

def extract_section(text, header):
    # find "## Header" or "### Header" line, capture until next ## / ### heading or end
    pat = re.compile(r'^#{1,3}\s*' + re.escape(header) + r'\s*$', re.MULTILINE)
    m = pat.search(text)
    if not m:
        return ""
    start = m.end()
    nxt = re.search(r'^#{1,3}\s', text[start:], re.MULTILINE)
    end = start + nxt.start() if nxt else len(text)
    return text[start:end]

def wikilinks(block):
    links = re.findall(r'\[\[([^\]|]+)(?:\|[^\]]+)?\]\]', block)
    out = []
    for l in links:
        l = l.strip()
        l = l.split('/')[-1]  # drop folder prefix like classification-su/
        out.append(l)
    return set(out)

def single_value(block):
    links = wikilinks(block)
    if links:
        return sorted(links)[0]
    # fallback: bare text line
    lines = [l.strip('*- \t') for l in block.splitlines() if l.strip()]
    return lines[0] if lines else None

def get_vector(text):
    # frontmatter fallback: vector: "indirect"
    fm = re.search(r'^vector:\s*"?(\w+)"?', text, re.MULTILINE)
    if fm and fm.group(1).lower() in ("direct", "indirect"):
        return fm.group(1).lower()
    block = extract_section(text, "Vector")
    val = block.strip().splitlines()
    for l in val:
        l = l.strip().strip('*').strip()
        if l.lower() in ("direct", "indirect"):
            return l.lower()
    return None

def parse_file(path):
    with open(path, encoding='utf-8') as f:
        text = f.read()
    dc_block = extract_section(text, "Deployment Context")
    ind_block = extract_section(text, "Industry")
    atk_block = extract_section(text, "Attack Types Used")
    ext_block = extract_section(text, "External Connections")
    res_block = extract_section(text, "Results")
    prev_block = extract_section(text, "Prevention Methodologies")
    return {
        "vector": get_vector(text),
        "deployment_context": single_value(dc_block),
        "industry": single_value(ind_block),
        "attack_types": wikilinks(atk_block),
        "external_connections": wikilinks(ext_block),
        "results": wikilinks(res_block),
        "prevention_methodologies": wikilinks(prev_block),
    }

def masi(a, b):
    if not a and not b:
        return 1.0
    if not a or not b:
        # one empty, one not -> disjoint
        inter = 0
    else:
        inter = len(a & b)
    union = len(a | b) if (a or b) else 0
    if union == 0:
        return 1.0
    j = inter / union
    if a == b:
        m = 1.0
    elif a and b and (a <= b or b <= a):
        m = 2/3
    elif inter > 0:
        m = 1/3
    else:
        m = 0.0
    return j * m

def dist_nominal(x, y):
    if x is None and y is None:
        return 0.0
    if x is None or y is None:
        return 1.0
    return 0.0 if x == y else 1.0

def dist_masi(a, b):
    return 1.0 - masi(a, b)

def krippendorff_2rater(vals1, vals2, distfn):
    n = len(vals1)
    assert len(vals2) == n
    Do = sum(distfn(vals1[i], vals2[i]) for i in range(n)) / n
    pooled = vals1 + vals2
    N = len(pooled)
    total = 0.0
    cnt = 0
    for i in range(N):
        for j in range(N):
            if i == j:
                continue
            total += distfn(pooled[i], pooled[j])
            cnt += 1
    De = total / cnt if cnt else 0.0
    if De == 0:
        return 1.0, Do, De
    alpha = 1 - Do/De
    return alpha, Do, De

def bootstrap_ci(vals1, vals2, distfn, n_boot=2000, seed=42):
    n = len(vals1)
    rng = random.Random(seed)
    alphas = []
    for _ in range(n_boot):
        idx = [rng.randrange(n) for _ in range(n)]
        b1 = [vals1[i] for i in idx]
        b2 = [vals2[i] for i in idx]
        a, _, _ = krippendorff_2rater(b1, b2, distfn)
        alphas.append(a)
    alphas.sort()
    lo = alphas[int(0.025*n_boot)]
    hi = alphas[int(0.975*n_boot)]
    return lo, hi

def raw_agreement(vals1, vals2, is_set=False):
    n = len(vals1)
    if is_set:
        agree = sum(1 for i in range(n) if vals1[i] == vals2[i])
    else:
        agree = sum(1 for i in range(n) if vals1[i] == vals2[i])
    return agree / n

def main():
    sh_files = sorted(glob.glob(os.path.join(SH_DIR, "*.md")))
    su_files = sorted(glob.glob(os.path.join(SU_DIR, "*.md")))
    sh_names = {os.path.basename(p) for p in sh_files}
    su_names = {os.path.basename(p) for p in su_files}
    assert sh_names == su_names, f"mismatch: {sh_names ^ su_names}"
    names = sorted(sh_names)
    print(f"n incidents matched: {len(names)}\n")

    sh_data = {name: parse_file(os.path.join(SH_DIR, name)) for name in names}
    su_data = {name: parse_file(os.path.join(SU_DIR, name)) for name in names}

    dims_nominal = ["vector", "deployment_context", "industry"]
    dims_masi = ["attack_types", "external_connections", "results", "prevention_methodologies"]

    print("=== NOMINAL DIMENSIONS ===")
    for dim in dims_nominal:
        v1 = [sh_data[n][dim] for n in names]
        v2 = [su_data[n][dim] for n in names]
        alpha, Do, De = krippendorff_2rater(v1, v2, dist_nominal)
        lo, hi = bootstrap_ci(v1, v2, dist_nominal)
        agree = raw_agreement(v1, v2)
        print(f"{dim}: alpha={alpha:+.3f} [{lo:+.2f},{hi:+.2f}]  raw_agree={agree*100:.1f}%  Do={Do:.3f} De={De:.3f}")
        # show disagreements
        disagreements = [(n, v1[i], v2[i]) for i, n in enumerate(names) if v1[i] != v2[i]]
        for n, a, b in disagreements:
            print(f"   DISAGREE [{dim}] {n[:60]}: sh={a!r} su={b!r}")
        # value distribution (most common)
        from collections import Counter
        c1 = Counter(v1); c2 = Counter(v2)
        print(f"   sh top values: {c1.most_common(3)}")
        print(f"   su top values: {c2.most_common(3)}")
        print()

    print("=== MASI (SET-VALUED) DIMENSIONS ===")
    for dim in dims_masi:
        v1 = [sh_data[n][dim] for n in names]
        v2 = [su_data[n][dim] for n in names]
        alpha, Do, De = krippendorff_2rater(v1, v2, dist_masi)
        lo, hi = bootstrap_ci(v1, v2, dist_masi)
        exact = sum(1 for i in range(len(names)) if v1[i] == v2[i]) / len(names)
        print(f"{dim}: alpha={alpha:+.3f} [{lo:+.2f},{hi:+.2f}]  exact_set_match={exact*100:.1f}%  Do={Do:.3f} De={De:.3f}")
        # tag frequency + skew
        from collections import Counter
        all_tags = set()
        for s in v1+v2:
            all_tags |= s
        rows = []
        for tag in sorted(all_tags):
            a_ct = sum(1 for s in v1 if tag in s)
            b_ct = sum(1 for s in v2 if tag in s)
            both = sum(1 for i in range(len(names)) if tag in v1[i] and tag in v2[i])
            only_a = a_ct - both
            only_b = b_ct - both
            rows.append((tag, a_ct, b_ct, both, only_a, only_b))
        rows.sort(key=lambda r: -(r[1]+r[2]))
        for tag, a_ct, b_ct, both, only_a, only_b in rows:
            print(f"   {tag:45s} sh={a_ct:2d} su={b_ct:2d} both={both:2d} only_sh={only_a:2d} only_su={only_b:2d}")
        print()

if __name__ == "__main__":
    main()
