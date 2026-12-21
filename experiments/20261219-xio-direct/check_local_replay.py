"""Finite omission rules and block validations only. No primitive inputs."""
from collections import Counter
from itertools import product
import json
from math import log, prod, sqrt


def tv_numerator(cube, colors, wt, restricted, g):
    total = sum(wt)
    marginal = Counter()
    for c, k in zip(colors, wt):
        if c:
            marginal[c] += k
    dist = 0
    for i, t in product(range(g), range(2)):
        cond = Counter()
        for z, c, k in zip(cube, colors, restricted[i]):
            if c and z[i] == t:
                cond[c] += 2*k
        ds = [marginal[c] - cond[c] for c in (1, 2)]
        dist += sum(map(abs, ds)) + abs(sum(ds))
    return dist, 4*g*total


def replace(z, block, new):
    x = list(z)
    for i, b in zip(block, new):
        x[i] = b
    return tuple(x)


def cases(g, m, cyclic):
    cube = list(product(range(2), repeat=g))
    decoys = list(product(range(2), repeat=m))
    blocks = [tuple((i+j) % g for j in range(m))
              for i in range(0, g, 1 if cyclic else m)]
    # Replay table and a deterministic orientation-free validator. The
    # latter runs the candidate at the coordinatewise minima in a block.
    table = []
    for z in cube:
        row = []
        for b in blocks:
            row.append([cube.index(replace(z, b, d if cyclic else
                                          [min(z[i], a) for i, a in zip(b, d)]))
                        for d in decoys])
        table.append(row)
    hits = count = rare = changed = 0
    closest = 0.0
    q, length = 2, 2
    unit = len(decoys)**length
    for colors in product(range(3), repeat=len(cube)):
        if not any(colors):
            continue
        count += 1
        score = []
        for row, c in zip(table, colors):
            score.append([unit-sum(colors[k] != c for k in js)**length
                          if c else 0 for js in row])
        if cyclic:
            wt = [sum(row)**q for row in score]
            restricted = [[sum(s for s, b in zip(row, blocks) if i not in b)**q
                           for row in score] for i in range(g)]
            den = (unit*len(blocks))**q
            total = sum(wt)
            loss = g*total - sum(map(sum, restricted))
            assert 0 <= loss <= q*m*total
            closest = max(closest, loss/(g*total))
            a = total/(len(cube)*den)
            fresh = sum(sum(t)**(q+1) for t in score)/(total*unit*len(blocks))
            assert fresh + 1e-12 >= a**(1/q)
            var = 2*(1-a**(1/q) + sqrt(log(2*length/a)/m)) + q*m/g
        else:
            assert g % m == 0
            wt = [prod(row) for row in score]
            restricted = [wt]*g
            den = unit**len(blocks)
            a = sum(wt)/(len(cube)*den)
            if not a:
                continue
            var = 6*sqrt(log(2*length/a)/m)
        hits += 1
        rare += int(a <= 1/4)
        num, scale = tv_numerator(cube, colors, wt, restricted, g)
        assert num <= scale*var + 1e-10
        changed += int(num > 0)
    return dict(mode="replay" if cyclic else "paired", g=g, m=m,
                nonempty=count, passing=hits, rare=rare,
                positive_trial_tv=changed, max_skip_fraction=closest)


def chunks():
    # A fresh block preserves each affected parity independently with
    # probability 1/2. Count the number of parities affected at all starts.
    g, m = 128, 8
    costs = Counter(len({((i+k) % g)//m for k in range(m)}) for i in range(g))
    assert costs == {1: 16, 2: 112}
    return dict(g=g, m=m, full_collision_denominator=2**(g//m),
                local_collision_denominators={2**k: v for k, v in costs.items()})


if __name__ == "__main__":
    print(json.dumps([cases(2, 2, False), cases(3, 1, False), cases(3, 1, True),
                      cases(3, 2, True), chunks()], indent=2))
