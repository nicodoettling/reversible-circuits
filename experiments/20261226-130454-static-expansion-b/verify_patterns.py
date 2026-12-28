"""Cross-check symbolic and truth counts and certify all labelled word totals."""
import csv
import json
from math import perm
from pathlib import Path


def data(name):
    with Path(name).open(encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    counts = {(int(r["len"]), int(r["used"]), int(r["hidden"]), int(r["kind"])):
              int(r["oriented_patterns"]) for r in rows}
    assert len(rows) == len(counts)
    return counts


def main():
    counts = data("patterns.csv")
    assert counts == data("truth.csv")
    # Independent counting recurrence by choosing fresh positions of the
    # three distinct wire names in the next gate.
    by_used = {0: 1}
    from math import comb
    for length in range(1, 6):
        by_used = {u: sum(by_used.get(u-t, 0) * comb(3, t) * perm(u-t, 3-t)
                          for t in range(4) if u >= t) for u in range(3,3*length+1)}
        layer = {(u,h,t): num for (l,u,h,t), num in counts.items() if l == length}
        for u, total in by_used.items():
            assert sum(v for (i,h,t), v in layer.items() if i == u) == total
        for n in range(3, 32):
            d = n*(n-1)*(n-2)//2
            label = lambda t: sum(v*perm(n,u) for (u,h,k), v in layer.items() if k == t)
            assert sum(map(label,range(3))) == (2*d)**length
            if length == 4:
                assert label(1) == 16*d*20*(n-3)
            if length == 5:
                assert label(0) == 32*d*20*(n-3)
        maxima = [max((h for (u,h,k) in layer if k == t),default=None) for t in range(3)]
        if length == 4:
            assert max(maxima[1:]) <= 3
        if length == 5:
            assert maxima[2] <= 3
        print(json.dumps(dict(length=length, patterns=sum(layer.values()), buckets=len(layer),
              assignments=sum(num*(1<<u) for (u,h,k), num in layer.items()),
              max_hidden_identity_letter_other=maxima, labelled_widths=[3,31])))


if __name__ == "__main__":
    main()
