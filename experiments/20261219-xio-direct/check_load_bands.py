"""Exact finite checks of Q158 pilot bands, signed draws and conflict cost."""
from fractions import Fraction as F
from itertools import product
import json
from math import prod


def bands(h, levels, d, w):
    rows = []
    for H in levels:
        opts = [True] if 2*h <= H else [False] if h >= H else [False, True]
        rows.append(opts)
    out = []
    for flags in product(*rows):
        assert flags[-1] and list(flags) == sorted(flags)
        tag = [i for i in range(len(flags)) if flags[i] and not (i and flags[i-1])]
        assert len(tag) == 1
        H = levels[tag[0]]
        R = max(1, h)
        assert H/8 <= R <= H
        # Both signed thresholds after squaring, rho=1/d.
        Hroot = 1 << ((H.bit_length()-1)//2)
        W0 = 4*d*w*Hroot
        assert F((d-1)**2, d**4 * H**2 * w**2)*R >= F(1, W0**2)
        assert F(1, (d*H*16*w)**2)*R <= F(1, (4*W0)**2)
        out.append(H)
    return out


def checks():
    # A domain is an ordered partial injection represented by a dictionary.
    n, d, w = 16, 16, 8
    pieces = [(F(1, 4), 1, {x: x for x in range(n)}),
              (F(1), 1, {0: 0}), (F(2), 1, {0: 1}), (F(2), -1, {0: 1})]
    for x in (2, 3):
        pieces.extend([(F(1, 2), 1, {x: 1}), (F(1, 2), -1, {x: 1})])
    load = [sum(a for a, _, f in pieces if x in f) for x in range(n)]
    dest = [sum(a for a, _, f in pieces if y in f.values()) for y in range(n)]
    assert sum(load) == sum(dest) <= n and min(max(load), max(dest)) > 1
    levels = (1, 4, 16)
    tested = sum(len(bands(F(j, 16), levels + (64,), d, w)) for j in range(513))
    total = sum(a for a, _, _ in pieces)
    assert total <= 8
    for H in levels:
        assert 4*H <= 32*total
    xs = [bands(h, levels, d, w) for h in load]
    report = []
    for H in levels:
        t = [a/(d*H+a) for a, _, _ in pieces]
        rows = [x for x in range(n) if H in xs[x]]
        votes = {x: [F(0)]*n for x in rows}
        conflict = {x: F(0) for x in rows}
        truth = {x: F(0) for x in rows}
        for mask in product([False, True], repeat=len(pieces)):
            prob = prod(p if b else 1-p for p, b in zip(t, mask))
            active = [j for j, b in enumerate(mask) if b]
            for x in rows:
                have = [j for j in active if x in pieces[j][2]]
                if len(have) != 1:
                    continue
                j, = have
                y = pieces[j][2][x]
                votes[x][y] += pieces[j][1]*prob
                if x == y:
                    truth[x] += prob
                    if any(i != j and y in pieces[i][2].values() for i in active):
                        conflict[x] += prob
        whole = F(0)
        for x in rows:
            pilot = prod(1/(1+a/H) for a, _, f in pieces if x in f)
            if 2*load[x] <= H:
                assert pilot >= F(3, 5)
            if load[x] >= H:
                assert pilot <= F(1, 2)
            norm = prod(1-p for p, (_, _, f) in zip(t, pieces) if x in f)/(d*H)
            for y in range(n):
                signed = sum(a*s for a, s, f in pieces if f.get(x) == y)
                assert votes[x][y] == norm*signed
                if x == y:
                    assert signed > 0 and signed**2*w**2 >= max(1, load[x])
                else:
                    assert signed <= 0 or signed**2*(16*w)**2 <= max(1, load[x])
            rate = conflict[x]/truth[x]
            assert rate <= dest[x]/(d*H)
            whole += rate
        assert whole <= F(n, d*H)
        report.append(dict(H=H, possible_rows=len(rows), conflict_sum=str(whole)))
    return dict(band_assignments=tested, max_row=str(max(load)), max_output=str(max(dest)),
                total=str(sum(load)), activation_masks=2**len(pieces), scales=report)


if __name__ == "__main__":
    print(json.dumps(checks(), indent=2))
