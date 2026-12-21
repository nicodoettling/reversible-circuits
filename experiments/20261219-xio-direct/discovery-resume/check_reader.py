"""Q135 toy reader: infer rules, guess selected labels, check all settings."""

import json
from collections import Counter
from itertools import combinations, permutations, product


def affine(values, bits=3):
    return tuple(values[0] ^ ((values[1] & x).bit_count() & 1)
                 for x in range(1 << bits))


bank = [affine((b, m)) for b, m in product(range(2), range(8))]


def solve(rows, target, parents):
    tables = {}
    for v in product(range(2), repeat=len(parents)):
        live = [x for x in range(8) if tuple(rows[p][x] for p in parents) == v]
        for g in bank:
            if all(g[x] == rows[target][x] for x in live):
                tables[v] = g
                break
        else:
            return None
    return tables


def build(rows, target, cuts):
    names = range(len(rows))
    rules = {}
    for y in names:
        for t in range(3):
            for ps in combinations(names, t):
                if y in ps:
                    continue
                sol = solve(rows, y, ps)
                if sol:
                    rules[y, ps] = sol
    frozen = {}
    for stage in range(len(cuts)+1):
        labels = {p: (1, p) for p in frozen}
        for _ in names:
            new = labels.copy()
            for (y, ps), tables in rules.items():
                if all(p in labels for p in ps):
                    cost = (1 + sum(labels[p][0] for p in ps)) << len(ps)
                    if y not in new or cost < new[y][0]:
                        new[y] = cost, (tables, [labels[p][1] for p in ps])
            labels = new
        if stage == len(cuts):
            return frozen, labels[target][1]
        y = min((p for p in cuts if p not in frozen and p in labels),
                key=lambda p: (labels[p][0], p))
        frozen[y] = labels[y][1]


def read(tree, x, guess):
    if isinstance(tree, int):
        return guess[tree]
    tables, inputs = tree
    return tables[tuple(read(t, x, guess) for t in inputs)][x]


def check():
    stats = Counter()
    # The last label is an arbitrary function of two earlier labels;
    # each label may use raw inputs. Include all hidden orders and cuts.
    for truth in range(16):
        a = bank[1]
        b = tuple((v & (x >> 1)) ^ (x >> 2) for x, v in enumerate(a))
        c = tuple(((truth >> (2*p+q)) & 1) ^ ((x >> 1) & 1)
                  for x, (p, q) in enumerate(zip(a, b)))
        for order in permutations(range(3)):
            rows = [(a, b, c)[j] for j in order]
            for mask in range(8):
                cuts = [p for p in range(3) if mask >> p & 1]
                frozen, output = build(rows, order.index(2), cuts)
                stats["trials"] += 1
                for x in range(8):
                    passing = []
                    for bits in product(range(2), repeat=len(cuts)):
                        guess = dict(zip(cuts, bits))
                        if all(read(t, x, guess) == guess[p] for p, t in frozen.items()):
                            passing.append(read(output, x, guess))
                        stats["settings"] += 1
                    assert passing == [c[x]]
                    stats["values"] += 1
    return stats


if __name__ == "__main__":
    print(json.dumps(check(), indent=2, sort_keys=True))
