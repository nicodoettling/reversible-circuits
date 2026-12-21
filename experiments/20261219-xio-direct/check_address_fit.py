"""Q203 finite word-law identities; probabilities exact, log tests numerical."""

from collections import Counter
from fractions import Fraction as Q
from itertools import product
import json
from math import isclose, log

from check_whole_history import G, I, P


def divergence(p, q):
    return sum(float(v)*log(v/q[k]) for k, v in p.items() if v)


def close(x, y):
    assert isclose(x, y, rel_tol=1e-10, abs_tol=1e-10), (x, y)


def evaluate(word):
    out = list(I)
    for g in word:
        out = [G[g][x] for x in out]
    return tuple(out)


def law_fit(h):
    paths = list(product(range(len(G)), repeat=h))
    images = {a: evaluate(a) for a in paths}
    w = {x: Q(1+x, sum(1+i for i in I)) for x in I}
    initial = {a: Q(1, len(paths)) for a in paths}

    def posterior(law):
        hits = {x: sum(law[a] for a in paths if images[a][x] == P[x]) for x in I}
        assert min(hits.values()) > 0
        r = {(x, a): w[x]*law[a]/hits[x] for a in paths for x in I
             if images[a][x] == P[x]}
        assert sum(r.values()) == 1
        return r, -sum(float(w[x])*log(hits[x]) for x in I)

    r, f = posterior(initial)
    marg = Counter()
    for (x, a), p in r.items():
        marg[a] += p
    occ = [Counter() for _ in range(h)]
    for a, p in marg.items():
        for i, g in enumerate(a):
            occ[i][g] += p
    assert all(sum(row.values()) == 1 for row in occ)
    fitted = {a: Q(1) for a in paths}
    for a in paths:
        for i, g in enumerate(a):
            fitted[a] *= occ[i][g]
    assert sum(fitted.values()) == 1
    r2, f2 = posterior(fitted)
    gain = sum(float(p)*log(fitted[a]/initial[a]) for a, p in marg.items() if p)
    info = divergence(r, {(x, a): w[x]*fitted[a] for x, a in r})
    close(info, f-gain)
    close(f-f2, gain+divergence(r, r2))
    assert gain >= -1e-10
    # Conditional information given the past letters and input.
    conditional = 0.0
    for i in range(h):
        joint = Counter()
        base = Counter()
        for (x, a), p in r.items():
            joint[x, a[:i], a[i]] += p
            base[x, a[:i]] += p
        for (x, prefix, g), p in joint.items():
            conditional += float(p)*log(p/base[x, prefix]/occ[i][g])
    close(info, conditional)

    # Joint image at an intermediate cut for fixed test inputs.
    cells = {a: tuple(evaluate(a[:h//2])[x] for x in (1, 4)) for a in paths}
    qr, sr = Counter(), Counter()
    for a, c in cells.items():
        qr[c] += fitted[a]
        sr[c] += marg[a]
    residual = 0.0
    for (x, a), p in r.items():
        c = cells[a]
        residual += float(p)*log((p/sr[c])/(w[x]*fitted[a]/qr[c]))
    close(residual, info-divergence(sr, qr))
    agreements = {a: sum(w[x] for x in I if images[a][x] == P[x]) for a in paths}
    best = max(sum(fitted[a]*agreements[a] for a in paths if cells[a] == c)/mass
               for c, mass in qr.items() if mass)
    assert log(best) >= -residual-1e-10
    return {"h": h, "paths": len(paths), "start": round(f, 9),
            "row_gain": round(gain, 9), "next": round(f2, 9),
            "information": round(info, 9), "after_cells": round(residual, 9),
            "cells": len(qr), "best_cell_agreement": str(best)}


if __name__ == "__main__":
    print(json.dumps([law_fit(h) for h in range(2, 7)], indent=2, sort_keys=True))
