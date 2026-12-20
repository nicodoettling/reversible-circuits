"""Q41: finite correctness checks only. Python standard library, no randomness."""

from collections import Counter
from itertools import combinations, product
import json
from math import factorial


def alphabet(n):
    names, gates = [], []
    for arity in range(3):
        for target in range(n):
            for controls in combinations([i for i in range(n) if i != target], arity):
                mask = sum(1 << i for i in controls)
                names.append((target,) + controls)
                gates.append(bytes(x ^ ((1 << target) if x & mask == mask else 0)
                                   for x in range(1 << n)))
    return names, gates


def check(n):
    names, gates = alphabet(n)
    e = bytes(range(1 << n))
    pad = bytes(256 - len(e))

    def mul(a, b):
        return b.translate(a + pad)

    def evaluate(w):
        p = e
        for g in w:
            p = mul(p, gates[g])
        return p

    def inverse(p):
        return bytes(p.index(i) for i in e)

    assert all(mul(g, g) == e for g in gates)
    # First discovery in ordered breadth-first search gives the reference.
    frontier, first, ways = [e], {e: ()}, Counter({e: 1})
    for p in frontier:
        for i, g in enumerate(gates):
            q = mul(p, g)
            if q not in first:
                frontier.append(q)
                first[q] = first[p] + (i,)
            if len(first[q]) == len(first[p]) + 1:
                ways[q] += ways[p]
    assert len(first) == factorial(1 << n)
    d = {p: len(w) for p, w in first.items()}
    last = {p: first[inverse(p)][::-1] for p in first}
    assert all(evaluate(w) == p and len(w) == d[p] for p, w in last.items())

    # Enumerate critical words by the product of their common interior.
    # Every geodesic spelling of that interior gives one such word.
    drops = Counter()
    for p in frontier:
        left = [mul(g, p) for g in gates if d[mul(g, p)] == d[p] + 1]
        right = [g for g in gates if d[mul(p, g)] == d[p] + 1]
        for a, b in product(left, right):
            m = d[p] + 2
            drop = m - d[mul(a, b)]
            if drop:
                assert drop in (1, 2)
                drops[(m, drop)] += ways[p]

    # The finite local routine only replies on a promised interval.
    # Scan shorter intervals first, tracking products of all suffixes.
    def reduce_word(w):
        while w:
            products = [e] * len(w)
            for k in range(1, len(w) + 1):
                for i in range(len(w) - k + 1):
                    p = mul(products[i], gates[w[i + k - 1]])
                    products[i] = p
                    if d[p] < k:
                        assert (k, k - d[p]) in drops
                        w = w[:i] + last[p] + w[i+k:]
                        break
                else:
                    continue
                break
            else:
                return w
        return ()

    def compile_word(w):
        x, out = reduce_word(w), ()
        while x:
            for i in range(len(gates)):
                y = reduce_word((i,) + x)
                if len(y) == len(x) - 1:
                    out, x = out + (i,), y
                    break
            else:
                raise AssertionError("missing first letter")
        return out

    pairs = 0
    for p, ref in first.items():
        assert compile_word(ref) == ref
        if n:
            alt = (0, 0) + last[p]
            assert compile_word(alt) == ref
            pairs += 1

    # Exact bracket search with just gates, identity, segments and inverses.
    def visible(w):
        dictionary = set(gates) | {e}
        for start in range(len(w)):
            p = e
            for i in w[start:]:
                p = mul(p, gates[i])
                dictionary.update((p, inverse(p)))
        root = evaluate(w)
        levels = [{e}, set(gates)]
        for k in range(2, len(w)):
            row = set()
            for r in range(1, k):
                row.update(mul(a, b) for a, b in product(levels[r], levels[k-r]))
            levels.append(row & dictionary)
        return any(root in row for row in levels)

    checked, miss = 0, None
    # Shortlex traversal of geodesic prefixes gives the first failed trial.
    prefixes = [((), e)]
    for w, p in prefixes:
        for i, g in enumerate(gates):
            q, v = mul(p, g), w + (i,)
            if d[q] == len(v):
                prefixes.append((v, q))
            elif d[evaluate(v[1:])] == len(w):
                checked += 1
                if not visible(v):
                    miss = {"word": [names[i] for i in v],
                            "optimum": [names[i] for i in first[q]],
                            "product": list(q)}
                    break
        if miss:
            break
    if not miss:
        assert checked == sum(drops.values())
    return {"n": n, "gates": len(gates), "endpoints": len(first),
            "diameter": max(d.values()), "unequal_pairs": pairs,
            "nonidentical_geodesic_choices": sum(first[p] != last[p] for p in first),
            "critical_counts_m_drop_count": [[m, k, v] for (m, k), v in sorted(drops.items())],
            "critical_total": sum(drops.values()), "dictionary_trials": checked,
            "first_missing": miss}


if __name__ == "__main__":
    print(json.dumps([check(n) for n in range(4)], indent=2))
