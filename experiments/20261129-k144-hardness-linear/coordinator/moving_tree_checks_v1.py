"""Independent direct enumeration for the two family-specific rank maps."""
from collections import defaultdict
from itertools import product
import json
import platform
import random

import address_tree_v1 as tree
import moving_lamp_v1 as moving
from clock_checks_v1 import eval_half


def line():
    cases, total = 0, 0
    for steps in range(5):
        layers = []
        for i in range(steps):
            layer = {}
            for p in (-1, 0, 1):
                moves = []
                for q in range(max(-1, p - 1), min(p + 1, 1) + 1):
                    if (p, q) == (-1, 0) and i == 2:
                        continue
                    mult = 1 + int(i % 2 == 1 and p == q)
                    z = tuple((8 * (q + 1) + j,) for j in range(mult))
                    o = tuple((8 * (q + 1) + j + 3,) for j in range(mult))
                    moves.append(moving.Move(q, z, o))
                layer[p] = moves
            layers.append(layer)
        paths = [(0, 0, ())]
        for layer in layers:
            paths = [(a.target, c ^ (b << (a.target + 1)), w + label)
                     for p, c, w in paths for a in layer[p]
                     for b, labels in enumerate((a.zero, a.one)) for label in labels]
        target = {w for p, c, w in paths if (p, c) == (0, 0)}
        table = moving.MovingRanks(layers)
        assert table.count == len(target)
        assert {table.unrank(k) for k in range(table.count)} == target
        cases += 1
        total += table.count
    return cases, total


def brute_row(depth, edges):
    todo = [((), edges, 0, ())]
    while todo:
        path, left, charge, word = todo.pop()
        if not path and not left:
            yield charge, word
            continue
        if path:
            b = path[-1]
            edge = tree.bank.EDGES[b]
            up = (142 + b,) * 2 + edge + (0,) * (6 - len(edge))
            todo.append((path[:-1], left, charge, word + up))
        if left and len(path) < depth:
            for b in (0, 1):
                child = path + (b,)
                edge = tree.bank.EDGES[b]
                down = (140 + b,) * 2 + edge[::-1] + (0,) * (6 - len(edge))
                mask = 1 << sum(x << i for i, x in enumerate(child))
                for bit in range(2 if len(child) == depth else 1):
                    label = tree.ACTIVE if bit else tree.QUIET
                    todo.append((child, left - 1, charge ^ (mask * bit), word + down + label))


def trees():
    rows = []
    for depth, budgets in [(1,(0,)),(1,(1,)),(2,(3,)),(3,(4,)),(2,(1,2)),(1,(2,2)),(2,(2,2))]:
        exact = set()
        for choices in product(*(brute_row(depth, h) for h in budgets)):
            mask = 0
            for charge, _ in choices:
                mask ^= charge
            if not mask:
                exact.add(tuple(w for _, w in choices))
        table = tree.AddressRanks(depth, budgets)
        assert table.count == len(exact)
        actual = {tuple(tree.native_row(depth, w) for w in table.unrank_trees(i))
                  for i in range(table.count)}
        assert actual == exact
        rows.append([depth, list(budgets), len(exact)])
    return rows


def physical():
    out = []
    for s in (15, 32):
        for fn, name in ((moving.sample, "moving"),(tree.sample, "two-row")):
            for seed in (18107, 93011, 509280):
                rng = random.Random(seed)
                w = fn(s, bits=rng.getrandbits)
                assert len(w) == 36 * s and len(set(w)) <= 144
                points = [tuple(rng.randrange(1, 1 << (3*s)) for _ in range(6))
                          for _ in range(3)]
                points.extend(tree.bank.point(s, 1, b) for b in (0,1))
                assert all(eval_half(s, w, p) == p for p in points)
                out.append([s, name, seed, len(points)])
    return out


if __name__ == "__main__":
    print(json.dumps({"python": platform.python_version(), "moving": line(),
                      "tree_exact": trees(), "actual": physical()}, indent=2))
