"""Explicit finite regressions for conditional counts, retries and block erasure."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json
import os
import platform
import sys
import tempfile


def cp1():
    accepted = Counter()
    hits = F(0)
    for x, e0, e1, f0, f1 in product(range(2), repeat=5):
        # (x,e0,e1,f0,f1) are independent before conditioning. Values e/f are
        # retained to enumerate the complete finite oracle.
        for b in range(2):
            accepted[("A", b)] += F(21, 2200*32)
            if x == b:
                accepted[("C", b)] += F(1, 11*32)
                hits += F(21, 2200*32)
        accepted[("D", 0)] += F(879, 1100*32)
    norm = sum(accepted.values())
    post = {key: v/norm for key, v in accepted.items()}
    assert norm == F(10, 11) and post["C", 0] == F(1, 20)
    assert post["A", 0] == F(21, 2000) and post["D", 0] == F(879, 1000)
    match = hits/norm
    conditional = post["A", 0]/(post["A", 0]+2*post["C", 0])
    assert conditional == F(21, 221) and match > F(1, 100)
    return {"normalizer": str(norm), "hit_twice": str(match), "claimed_upper": "1/100",
            "second_incidence": str(conditional), "gamma": "1/10"}


def marked():
    # Three bits encode actual endpoint, deletion endpoint and specialization.
    labels = (4, 5, 2, 7)
    masks = {(0, 0), (0, 1)}
    counts = Counter()
    fibers = {}
    for w in product(range(4), repeat=6):
        v = 0
        for a in w:
            v ^= labels[a]
        if v & 4:
            continue
        counts["true"] += 1
        if v & 2:
            continue
        counts["joint"] += 1
        if v & 1:
            counts["aux_nontrivial"] += 1
        which = next((i for i in (0, 2, 4) if w[i:i+2] in masks), None)
        if which is None:
            counts["no_mark"] += 1
        else:
            key = which, w[:which]+w[which+2:]
            fibers.setdefault(key, Counter())[v & 1] += 1
    assert all(row == {0: 1, 1: 1} for row in fibers.values())
    unmarked = F(counts["no_mark"], counts["joint"])
    assert unmarked <= F(7, 8)**3
    assert F(counts["joint"], counts["true"]) >= F(1, 2)
    # The 2-symbol C2 walk has marked blocks 00,11. Two nonmarked blocks
    # produce a joint return, giving an exact counterexample to the even-b bound.
    c2 = [w for w in product(range(2), repeat=4) if sum(w)%2 == 0]
    even = F(sum(w[0] != w[1] and w[2] != w[3] for w in c2), len(c2))
    assert even == F(1, 2) and even > F(1, 4)
    return {"counts": counts, "outside_fibers": len(fibers), "unmarked_given_joint": str(unmarked),
            "odd_bound": str(F(7,8)**3), "even_counterexample": str(even), "even_false_bound": "1/4"}


def retries():
    # One two-bit tape per attempt with outcomes reject/reject/sentinel/hit.
    # Replacing EVERY sentinel by an independent fair Bernoulli is observable.
    total = Counter()
    for a, b, f in product(range(4), range(4), range(2)):
        result = next((x for x in (a,b) if x >= 2), 2)
        total[int(result == 3 or (result == 2 and f))] += 1
    p = F(total[1], sum(total.values()))
    weights = 1 + F(1,2)
    expected = weights * F(1,4) + (F(1,2)**2 + weights * F(1,4)) * F(1,2)
    assert p == expected == F(11,16)
    return {"test_probability": str(p), "replace_exhaustion_only_wrong": str(weights*F(1,4)+F(1,8)),
            "accepted_sentinel_mass": str(weights*F(1,4)), "exhaustion": "1/4"}


if __name__ == "__main__":
    target = Path(sys.argv[1])
    result = {"job": "j003", "python": platform.python_version(), "seed": None,
              "cp1": cp1(), "marked_blocks": marked(), "retry_model": retries()}
    with tempfile.NamedTemporaryFile("w", prefix=".j003-", dir=target.parent, delete=False) as f:
        json.dump(result, f, indent=2)
        f.write("\n")
        tmp = f.name
    os.replace(tmp, target)
    print("j003 passed CP-1, marked-block counts, even-slot counterexample and sentinel mixture")
