#!/usr/bin/env python3
"""Cross-validate the custom Krippendorff's-alpha implementation (kalpha.py)
against two independent reference implementations:
  - the `krippendorff` PyPI package (nominal distance, single-valued fields)
  - `nltk.metrics.agreement.AnnotationTask` with `nltk.metrics.distance.masi_distance`
    (set-valued fields)
Run with the venv that has both packages installed.
"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from kalpha import SH_DIR, SU_DIR, parse_file, krippendorff_2rater, dist_nominal, dist_masi
import glob

import krippendorff as kref
from nltk.metrics.agreement import AnnotationTask
from nltk.metrics.distance import masi_distance as _masi_distance_raw

def masi_distance(a, b):
    # nltk's masi_distance divides by len(a|b) unguarded; when both sets are
    # empty this is 0/0. The standard (and this project's own) convention is
    # that two empty sets are identical, i.e. distance 0. Patch that one case;
    # defer to nltk's own implementation for everything else.
    if not a and not b:
        return 0.0
    return _masi_distance_raw(a, b)

sh_files = sorted(glob.glob(os.path.join(SH_DIR, "*.md")))
su_files = sorted(glob.glob(os.path.join(SU_DIR, "*.md")))
names = sorted(os.path.basename(p) for p in sh_files)
assert names == sorted(os.path.basename(p) for p in su_files)

sh_data = {n: parse_file(os.path.join(SH_DIR, n)) for n in names}
su_data = {n: parse_file(os.path.join(SU_DIR, n)) for n in names}

nominal_dims = ["vector", "deployment_context", "industry"]
masi_dims = ["attack_types", "external_connections", "results", "prevention_methodologies"]

print(f"n = {len(names)} matched incidents\n")
print(f"{'Dimension':<28} {'mine':>10} {'reference':>10} {'match?':>8}")
print("-" * 60)

for dim in nominal_dims:
    v1 = [sh_data[n][dim] for n in names]
    v2 = [su_data[n][dim] for n in names]
    mine, _, _ = krippendorff_2rater(v1, v2, dist_nominal)
    ref = kref.alpha(reliability_data=[v1, v2], level_of_measurement="nominal")
    match = "YES" if abs(mine - ref) < 1e-9 else f"DIFF={mine-ref:.6f}"
    print(f"{dim:<28} {mine:>10.6f} {ref:>10.6f} {match:>8}")

for dim in masi_dims:
    v1 = [sh_data[n][dim] for n in names]
    v2 = [su_data[n][dim] for n in names]
    mine, _, _ = krippendorff_2rater(v1, v2, dist_masi)

    # Build nltk AnnotationTask triples: (coder, item, label-as-frozenset)
    triples = []
    for i, n in enumerate(names):
        triples.append(("sh", n, frozenset(v1[i])))
        triples.append(("su", n, frozenset(v2[i])))
    task = AnnotationTask(data=triples, distance=masi_distance)
    ref = task.alpha()
    match = "YES" if abs(mine - ref) < 1e-9 else f"DIFF={mine-ref:.6f}"
    print(f"{dim:<28} {mine:>10.6f} {ref:>10.6f} {match:>8}")
