"""Q150: exact branch probabilities on two wires, no sampling."""

from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import product
import json


ID = tuple(range(4))
GATES = [ID, (1, 0, 3, 2), (2, 3, 0, 1), (0, 1, 3, 2), (0, 3, 2, 1)]


def compose(p, q):
    return tuple(q[i] for i in p)


def residual(p, target):
    return tuple(target[p.index(i)] for i in ID)


def endpoint(word):
    p = ID
    for letter in word:
        p = compose(p, GATES[letter])
    return p


@cache
def counts(size):
    return Counter(endpoint(w) for w in product(range(5), repeat=size))


def project(table, target):
    images = sorted(table)
    mass = [table[p] for p in images]

    def inner(x, y):
        return sum(a * b * m for a, b, m in zip(x, y, mass))

    z = [F(1) for _ in images]
    basis = []
    for i, j in product(ID, repeat=2):
        v = [F((p[i] == j) - (target[i] == j)) for p in images]
        for u, denom in basis:
            alpha = inner(u, v) / denom
            v = [x - alpha * y for x, y in zip(v, u)]
        if any(v):
            denom = inner(v, v)
            basis.append((v, denom))
            scale = inner(v, z) / denom
            z = [a - scale * b for a, b in zip(z, v)]
    g = inner(z, z)
    assert sum(a * m for a, m in zip(z, mass)) == g
    for i, j in product(ID, repeat=2):
        assert sum(a * m for a, m, p in zip(z, mass, images) if p[i] == j) == g * (target[i] == j)
    assert g >= table[target]
    return g


@cache
def capacity(size, target, probes):
    table = counts(size)
    best = project(table, target)
    if probes:
        for i in ID:
            part = Counter({p: m for p, m in table.items() if p[i] == target[i]})
            best = min(best, project(part, target))
    return best


def run(target, layout, probes, stats):
    # Direct forward propagation over the tree of block endpoints.
    total = sum(layout)
    h_root = int(capacity(total, target, probes))
    assert h_root >= counts(total)[target] > 0
    queue = [(ID, 1, F(1), F(1))]
    size = total
    rejected = F(0)
    for length in layout:
        next_layer = []
        for prefix, mult, prob, rebate in queue:
            t = residual(prefix, target)
            g = capacity(size, t, probes)
            h = mult * int(g)
            assert prob == h * rebate / h_root
            children = []
            raw = F(0)
            for block, repeats in counts(length).items():
                new = compose(prefix, block)
                rem = residual(new, target)
                m = mult * repeats
                g_child = capacity(size - length, rem, probes)
                h_child = m * int(g_child)
                raw += m * g_child
                assert h_child >= m * counts(size - length)[rem]
                if not counts(size - length)[rem]:
                    stats["false_child_positive"] += int(bool(h_child))
                    stats["false_child_pruned_by_floor"] += int(0 < g_child < 1)
                if h_child:
                    children.append((new, m, h_child))
            bill = sum(c for _, _, c in children)
            assert bill <= h and raw <= mult * g
            stats["positive_parents"] += 1
            if not bill:
                rejected += prob
                stats["dead_parents"] += 1
                continue
            stats["strict_rebates"] += int(bill < h)
            for new, m, c in children:
                next_layer.append((new, m, prob * c / bill, rebate * h / bill))
        size -= length
        queue = next_layer
    assert all(p == target for p, _, _, _ in queue)
    assert sum(m for _, m, _, _ in queue) == counts(total)[target]
    success = sum(prob for _, _, prob, _ in queue)
    assert success + rejected == 1
    # Compute the rebate formula separately on each winning letter string.
    formula = F(0)
    for word in product(range(5), repeat=total):
        if endpoint(word) != target:
            continue
        size, t, term = total, target, F(1, h_root)
        for length in layout:
            h = int(capacity(size, t, probes))
            bill = sum(m * int(capacity(size - length, residual(q, t), probes))
                       for q, m in counts(length).items())
            term *= F(h, bill)
            offset = total - size
            t = residual(endpoint(word[offset:offset + length]), t)
            size -= length
        assert t == ID
        formula += term
        stats["witness_paths"] += 1
    assert formula == success
    return success


def main():
    report = {}
    for layout in [(1, 1, 1, 1), (2, 1, 1), (2, 2)]:
        for probes in (False, True):
            stats = Counter()
            results = [run(t, layout, probes, stats) for t in counts(sum(layout))]
            stats["incomplete"] = sum(p < 1 for p in results)
            report["".join(map(str, layout)) + ("-point" if probes else "-flat")] = {
                "minimum": str(min(results)), "targets": len(results), **stats}
    print(json.dumps(report, sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
