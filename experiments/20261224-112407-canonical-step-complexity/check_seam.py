"""Exact checks for the two-record boundary lemma, with a restricted gate alphabet."""
import json
from itertools import product
from collections import defaultdict, Counter
from fractions import Fraction as F


def emit(kind, **kwargs):
    print(json.dumps(dict(kind=kind, **kwargs), sort_keys=True))


def layout(m):
    k, r = divmod(m, 10)
    assert r % 2 == 1
    return (4, 1) * k + (1,) * r + (1, 4) * k


def check_layout():
    total = maxshift = 0
    for m in range(101, 2002, 2):
        sizes = layout(m)
        assert sizes == sizes[::-1] and len(sizes) % 2 == 1 and sum(sizes) == m
        assert all(((len(sizes) - j) % 2) != (j % 2) for j in range(1, len(sizes)))
        good = set()
        u = 0
        for b in sizes:
            if b == 4:
                good.add(u)
            u += b
        for i in range(m-3):
            s = 1 if 2*i+4 <= m else -1
            j = next(b for b in range(16) if i+2*b*s in good)
            maxshift = max(maxshift, j)
            total += 1
    emit("layout", lengths=951, windows=total, max_squares=maxshift)


def gate(a, b, t):
    return bytes(x ^ ((((x >> a) & (x >> b)) & 1) << t) for x in range(256))


I = bytes(range(256))
G = [gate(*a) for a in ((0,1,2), (3,4,5), (1,2,3), (0,5,4))]
d = len(G)
U = G[0].translate(G[1])
assert U == G[1].translate(G[0]) and U != I


def act(w):
    x = I
    for g in reversed(w):
        x = x.translate(G[g])
    return x


def flip(w, k):
    sq = w[k-1:k+1]
    if sq in ((0, 0), (1, 1)):
        return w[:k-1] + (1-sq[0],) * 2 + w[k+1:]
    return w


def check_classes():
    for k, l in [(4,1), (1,4), (1,1), (4,4)]:
        def key(w):
            return act(w[:k]), act(w[k:])
        weights = defaultdict(Counter)
        modes = defaultdict(set)
        for w in product(range(d), repeat=k+l):
            a = key(w)
            b = key(flip(w, k))
            weights[a][b] += 1
            if a != b:
                modes[a].add(w[k])
                assert b == (U.translate(a[0]), a[1].translate(U))
        partial = 0
        for a, D in weights.items():
            assert len(set(D)-{a}) <= 1
            for b, c in D.items():
                assert weights[b][a] == c
                if b != a and c < sum(D.values()):
                    partial += 1
        emit("local", k=k, l=l, words=d**(k+l), records=len(weights),
             moving=len(modes), partial=partial, double=sum(len(D)==2 for D in modes.values()))


def check_unmarked():
    # A palindromic (1,4,1,4,1) arrangement with two disjoint odd boundaries.
    # Restrict to three letters and let the remote record be the outcome
    # of one specified boundary-crossing heat bath on a fresh representative.
    # For each source, sum exact random-test expectations over all those draws
    # to avoid storing a joint distribution.
    ds = 3
    k = (1,6)
    alphabet = range(ds)
    mid = defaultdict(list)
    for u in product(alphabet, repeat=4):
        mid[act(u)].append(u)

    def rec(w):
        return G[w[0]],act(w[1:5]),G[w[5]],act(w[6:10]),G[w[10]]

    names = {p:i for i,p in enumerate(dict.fromkeys(list(G[:ds]) + list(mid)))}

    def num(r):
        return sum(names[p] * len(names)**i for i,p in enumerate(r))

    def test(a, b):
        return ((num(a) * 1125899906842679 + num(b) * 31337)**3 % 997) < 401

    stats = defaultdict(Counter)
    edges = defaultdict(Counter)
    hits = defaultdict(Counter)
    for w in product(alphabet, repeat=11):
        a = rec(w)
        opts = mid[act(w[3:7])]
        for u in opts:
            stats[a][rec(w[:3]+u+w[7:])] += F(1, len(opts))
        for j in k:
            b = rec(flip(w, j))
            edges[a][b] += 1
            if b != a:
                hits[a][b] += 1

    def mean(o, z):
        return sum(p for c,p in stats[z].items() if test(o,c)) / sum(stats[z].values())

    uncond = cond = 0
    for a,E in edges.items():
        for b,c in E.items():
            if b != a:
                uncond += c * (mean(a,a)-mean(b,a))
                cond += hits[a][b] * (mean(a,a)-mean(a,b))
    p = sum(sum(D.values()) for D in hits.values())
    assert p == len(k)*2*ds**9
    assert uncond != 0
    assert uncond / (len(k)*ds**11) == F(2,ds**2) * cond / p
    emit("unmarked", words=ds**11, source_records=len(stats), active_choices=p,
         unconditional=str(uncond / (len(k)*ds**11)), conditional=str(cond / p))


if __name__ == "__main__":
    check_layout()
    check_classes()
    check_unmarked()
