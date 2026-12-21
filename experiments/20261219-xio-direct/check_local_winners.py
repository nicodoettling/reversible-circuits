"""Q144: exact small simultaneous permutations and protected products."""
from collections import Counter
from fractions import Fraction
from itertools import combinations
import json

from check_frequency_transport import apply, compose, cycle, dist, inv


def graphs(n, body, toggle):
    # Low bit chooses a strong or weak row. Permute the two blocks
    # jointly; every choice is an actual reversible word.
    size = 1 << n
    target = apply(body, size)
    law = []
    for high in (0, 1):
        for low in range(16):
            path = []
            if high:
                path += [toggle(0, 0), toggle(1, 1), toggle(0, 0)]
                # Identity before guarding. If both high flips are
                # suppressed, the last low flip need not cancel.
                hi = toggle(n-1, 0)
                mix = toggle(0, 1 << (n-1))
                path += [hi, mix, hi, mix, toggle(0, 0)]
            path += [toggle(j+1, 1) for j in range(4) if (low >> j) & 1]
            path += body
            law.append(((2-high) * (15 if low == 0 else 7), path, apply(path, size)))
    assert sum(m for m, _, _ in law) == 360
    # Period 360; K=360, W=16. Every sample length is a multiple
    # of the period, so frequency and score are exact in this test.
    first, weights, flags = {}, {}, {}
    layers = []
    theta = Fraction(1, 32)
    while theta <= 1:
        layers.append([])
        theta *= Fraction(9, 8)
    for x in range(size):
        mass = Counter()
        for i, (m, _, image) in enumerate(law):
            mass[image[x]] += m
            first.setdefault((x, image[x]), i)
        weights[x] = mass
        for y, count in mass.items():
            f = Fraction(count, 360)
            r = Fraction(1, 16)
            while 2*r <= f:
                r *= 2
            q, t = 360/r, 360*r*256
            assert q >= 360 and q % 360 == t % 360 == 0
            limit = Fraction(1, 32)
            for j, layer in enumerate(layers):
                if f >= limit:
                    layer.append((first[x, y], x, y))
                limit *= Fraction(9, 8)
        flags[x] = max(j for j, layer in enumerate(layers) if any(v == x for _, v, _ in layer))
    rev = inv(target)
    assert min(weights[x][target[x]] for x in range(size)) == 45
    assert max(m for x, row in weights.items() for y, m in row.items() if y != target[x]) == 120
    for x, row in weights.items():
        for y, count in row.items():
            if y != target[x]:
                assert 2*count <= min(row[target[x]], weights[rev[y]][y])
        hits = [(v, y) for _, v, y in layers[flags[x]] if v == x or y == target[x]]
        assert hits == [(x, target[x])]
    return target, law, layers, flags


def trial(n, rotations):
    width, size = 3, 1 << n
    step, identity = size >> width, tuple(range(size))
    prefixes = tuple(range(1 << width))

    def toggle(j, mask):
        return tuple(v ^ ((1 << j) if v & mask == mask else 0) for v in identity)

    base = [toggle((i+1) % n, 1 << i) for i in range(n)]
    base.extend([toggle(n-1, 3), toggle(0, 0), toggle(n-2, 0)])
    totals = Counter()
    for off in range(rotations):
        body = base[off:] + base[:off]
        p, law, layers, flags = graphs(n, body, toggle)
        used = sorted(set(flags.values()))
        assert len(used) == 2
        repaired = [identity] * (n-width)
        best_errors = 0
        for c in prefixes:
            sources = set(range(c*step, (c+1)*step))
            active = {j: sorted(t for t in layers[j] if t[1] in sources) for j in used}
            best = None
            for helpers in combinations([v for v in prefixes if v != c], 4):
                a, b, g, h = (v*step for v in helpers)
                forbidden = {x for x in identity if x//step in helpers}
                guarded = {i: apply(law[i][1], size, forbidden)
                           for layer in active.values() for i, _, _ in layer}
                actual, dropped = identity, set()
                for j, edges in active.items():
                    v = unfiltered = select = identity
                    selected = [x for x in sources if flags[x] == j]
                    totals["unselected_edges"] += len(edges) - len(selected)
                    for i, x, y in edges:
                        z, dest = x % step, guarded[i][x]
                        gate = cycle(size, [a+z, dest, b+z])
                        unfiltered = compose(gate, unfiltered)
                        if dest == y:
                            v = compose(gate, v)
                        elif flags[x] == j:
                            dropped.add(x)
                        else:
                            totals["redirected_others"] += 1
                    for x in selected:
                        z = x % step
                        select = compose(cycle(size, [a+z, g+z, h+z]), select)
                        assert v[a+z] == (a+z if x in dropped else p[x])
                        if x not in dropped and unfiltered[a+z] != p[x]:
                            totals["unfiltered_lost"] += 1
                    actual = compose(compose(v, compose(select, inv(v))), actual)
                totals["helper_choices"] += 1
                totals["dropped"] += len(dropped)
                for x in sources:
                    assert actual[h+x % step] == (a+x % step if x in dropped else p[x])
                factors = []
                for bit in range(n-width):
                    flip = tuple(x ^ (1 << bit) if h <= x < h+step else x for x in identity)
                    swap = tuple(x ^ (1 << bit) if x in sources else x for x in identity)
                    got = compose(actual, compose(flip, inv(actual)))
                    assert dist(got, compose(p, compose(swap, inv(p)))) <= 4*len(dropped)
                    factors.append(got)
                best = min(best, (len(dropped), factors)) if best else (len(dropped), factors)
            best_errors += best[0]
            repaired = [compose(q, w) for q, w in zip(best[1], repaired)]
        for bit, result in enumerate(repaired):
            target = compose(p, compose(toggle(bit, 0), inv(p)))
            assert dist(result, target) <= 4*best_errors
            correction = compose(target, inv(result))
            assert compose(correction, result) == target
            totals["full_conjugates"] += 1
            totals["points_repaired"] += dist(result, target)
    assert totals["unfiltered_lost"] > 0
    return dict(n=n, rotations=rotations, flag_indices=used, totals=totals)


if __name__ == "__main__":
    print(json.dumps([trial(6, 5), trial(7, 3)], indent=2))
