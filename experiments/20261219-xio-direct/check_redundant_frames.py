"""Q47: small deterministic checks on noisy tables of dot products."""

import json
from itertools import product


def dot(x, y):
    return (x & y).bit_count() & 1


V = tuple(range(4))
W = 32
FRAME = V * (W // len(V))
ALL = list(product(V, repeat=2))
IDENTITY = (1, 2)


def act(mat, x):
    return dot(mat[0], x) + 2 * dot(mat[1], x)


def mm(a, b):
    return tuple((b[0] if r & 1 else 0) ^ (b[1] if r & 2 else 0) for r in a)


INV = {a: b for a, b in product(ALL, repeat=2) if mm(a, b) == IDENTITY}


def table(u, v, mat=IDENTITY):
    rows = [sum(dot(y, act(mat, x)) << i for i, x in enumerate(v)) for y in V]
    return tuple(rows[y] for y in u)


def distance(a, b):
    return sum((x ^ y).bit_count() for x, y in zip(a, b))


def flip(rows, i, j):
    return rows[:i] + (rows[i] ^ (1 << j),) + rows[i + 1:]


def decode(obs):
    # Repeated row indices with identical contents induce the same candidate.
    labels = set()
    for chosen in product(sorted(set(obs)), repeat=4):
        v = tuple(min(V, key=lambda x: sum(dot(y, x) ^ ((chosen[y] >> j) & 1)
                                            for y in V)) for j in range(W))
        labels.add(v)
    for v in labels:
        if min(sum(dot(y, x) for x in v) for y in V[1:]) * 100 < 45 * W:
            continue
        profiles = table(V, v)
        u = tuple(min(V, key=lambda y: (profiles[y] ^ row).bit_count()) for row in obs)
        if distance(table(u, v), obs) * 1000 <= 6 * W * W:
            yield u, v


def alignment(u, v):
    for p, pinv in INV.items():
        bad_y = sum(mm((y,), p)[0] != z for y, z in zip(FRAME, u))
        bad_x = sum(act(pinv, x) != z for x, z in zip(FRAME, v))
        if bad_y * 100 <= 7 * W and bad_x * 1000 < 17 * W:
            return p
    raise AssertionError("no aligned frames")


def check_frames():
    assert 1000 <= W * W
    base = table(FRAME, FRAME)
    observations = [base] + [flip(base, i, j) for i in V for j in V]
    retained = set()
    count = 0
    for obs in observations:
        choices = list(decode(obs))
        assert choices
        for u, v in choices:
            retained.add((u, v, alignment(u, v)))
            count += 1
    moves = 0
    for (u, _, p), (_, v, q) in product(retained, repeat=2):
        predictions = {a: table(u, v, a) for a in ALL}
        for b in INV:
            truth = table(FRAME, FRAME, b)
            desired = mm(mm(INV[p], b), q)
            costs = {a: distance(truth, pred) for a, pred in predictions.items()}
            # A flip anywhere can shrink the difference in costs by at most two.
            assert min(c for a, c in costs.items() if a != desired) > costs[desired] + 2
            assert mm(mm(p, desired), INV[q]) == b
            moves += 1
    return dict(observation_types=len(observations), retained=count,
                distinct_frames=len(retained), transition_checks=moves)


def check_extension():
    # Dense subsets of the three-bit cube. Check the representative choices
    # needed to extend additive maps and the rank of the relation space.
    counts = {}
    for mask in range(256):
        d = [x for x in range(8) if mask >> x & 1]
        if 3 * len(d) <= 16:
            continue
        assert all(any(a ^ z in d and a ^ z ^ t in d for a in d)
                   for z in range(8) for t in range(8))
        choices = {z: [(x, y) for x, y in product(d, repeat=2) if x ^ y == z]
                   for z in range(8)}
        good = 0
        for f in range(256):
            if f & ~mask:
                continue
            images = {z: {((f >> x) ^ (f >> y)) & 1 for x, y in choices[z]}
                      for z in range(8)}
            if any(len(s) != 1 for s in images.values()):
                continue
            g = [next(iter(images[z])) for z in range(8)]
            if any(g[x] != (f >> x) & 1 for x in d):
                continue
            assert all(g[x ^ y] == g[x] ^ g[y] for x in range(8) for y in range(8))
            good += 1
        assert good == 8
        counts[len(d)] = counts.get(len(d), 0) + good
    return counts


if __name__ == "__main__":
    print(json.dumps({**check_frames(), "scalar_extensions": check_extension()},
                     indent=2, sort_keys=True))
