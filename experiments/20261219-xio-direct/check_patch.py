"""Q37 four-slot potential and a positive two-window sweep."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product, permutations
import json


ID = (1, 2, 4)


def mul(a, b):
    return tuple((b[0] if r & 1 else 0) ^ (b[1] if r & 2 else 0) ^
                 (b[2] if r & 4 else 0) for r in a)


def times(a, b):
    return tuple(mul(r, s) for r, s in zip(a, b))


def letters(h):
    yield (ID,)*(1 << h)
    for i, j in permutations(range(3), 2):
        t = list(ID)
        t[i] ^= 1 << j
        yield (tuple(t),)*(1 << h)
        for k, s in product(range(h), range(2)):
            yield tuple(tuple(t) if (x >> k) & 1 == s else ID
                        for x in range(1 << h))


def obstruction(h, counts):
    D = list(letters(h))
    # For <=2 address bits support never prevents an insertion.
    def neighbors(w, i):
        a, b = w[i:i+2]
        if b not in D:
            return {w}
        p = times(a, b)
        return {w[:i]+(times(p, t), t)+w[i+2:] for t in D}

    cycle = []
    for i in range(3):
        m = list(ID)
        m[i] ^= 1 << ((i+1) % 3)
        cycle.append((tuple(m),)*(1 << h))
    for b, e in permutations(cycle, 2):
        factors = [(s, t) for s in D for t in D if times(s, t) == times(b, e)]
        assert factors == [(b, e)]
        counts["unique_products"] += 1
        x, y = (b, b, b, b), (b, e, e, b)
        assert y in neighbors(x, 1)
        high = (neighbors(x, 0) | neighbors(x, 2)) - {x}
        low = set().union(*(neighbors(p, i) for p in (x, y) for i in range(3)))
        low -= high | {x}
        assert y in low
        for t in high:
            for i in range(3):
                assert neighbors(t, i).isdisjoint(low)
                counts["no_direct_edges"] += len(low)
        # Exact values relative to each starting vertex, with arbitrary
        # row probabilities (tested atom by atom).
        for src, i in product((x, y), range(3)):
            for t in neighbors(src, i):
                value = 2 if t in high else int(t == x)
                if src == x:
                    assert value == (1 if t == x else 0 if i == 1 else 2)
                else:
                    assert value == int(i == 1 and t == x)
                counts["cost_atoms"] += 1


def window(counts):
    e, a, b = (0, 1, 2), (1, 0, 2), (0, 2, 1)
    def evaluate(w):
        p = e
        for g in w:
            p = tuple(p[i] for i in g)
        return p

    outer, shared = (e, a, b), (e, a)
    states = list(product(outer, outer, shared, outer, outer))
    by_key = defaultdict(list)
    def key(x, i):
        return i, x[:i], evaluate(x[i:i+3]), x[i+3:]

    for x, i in product(states, (0, 2)):
        by_key[key(x, i)].append(x)
    representatives = {}
    signatures = set()
    for x in states:
        # The first window commits only its first two slots.
        y = min(by_key[key(x, 0)])
        z = min(by_key[key(y, 2)])
        assert evaluate(x) == evaluate(z)
        coset = tuple(sorted(evaluate(x[:2]+(s,)) for s in shared))
        fingerprint = (evaluate(x), coset)
        assert representatives.setdefault(fingerprint, z) == z
        signatures.add(z)
        counts["window_normalizations"] += 1
    assert len(signatures) == len(representatives)
    counts["window_components"] = len(signatures)
    for order in ((0, 2), (2, 0)):
        outputs = {}
        for x in states:
            law = {x: Fraction(1)}
            for i in order:
                nxt = Counter()
                for y, p in law.items():
                    choices = by_key[key(y, i)]
                    for z in choices:
                        assert evaluate(z) == evaluate(x)
                        nxt[z] += p / len(choices)
                law = nxt
            assert sum(law.values()) == 1
            outputs[x] = law
            counts["sweep_laws"] += 1
        for group in by_key.values():
            for x, y in permutations(group, 2):
                assert outputs[x] == outputs[y]
                counts["equal_sweep_pairs"] += 1


def main():
    counts = Counter()
    for h in range(3):
        obstruction(h, counts)
    window(counts)
    print(json.dumps(dict(sorted(counts.items())), indent=2))


if __name__ == "__main__":
    main()
