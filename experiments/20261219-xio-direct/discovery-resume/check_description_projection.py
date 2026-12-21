"""Small exact checks for description-space projection and cut selection."""

import json
from collections import Counter
from fractions import Fraction as F
from itertools import product


N, A, T, W = 4, 5, 3, 2
GATES = [tuple(x ^ mask for x in range(N)) for mask in (0, 1, 2)]
GATES += [tuple(x ^ target if x & control else x for x in range(N))
          for control, target in [(1, 2), (2, 1)]]


def endpoint(word):
    p = tuple(range(N))
    for j in word:
        p = tuple(GATES[j][x] for x in p)
    return p


def dot(u, v):
    return sum(a * b for a, b in zip(u, v))


def subtract(u, v, t):
    return [a - t * b for a, b in zip(u, v)]


def suffix_checks(m, t, out):
    # Columns indexed by suffix name, each a vector over actual prefixes.
    b = dict(m)
    initial = sum(dot(v, v) for v in b.values())
    for step in range(A):
        norms = {i: dot(v, v) for i, v in b.items()}
        e = sum(norms.values())
        if not e:
            break
        # Use the smaller of the two dimensions for the covariance.
        rows = list(zip(*b.values()))
        if len(rows) < len(b):
            cov = [[dot(u, v) for u in rows] for v in rows]
            nums = {i: dot(v, [dot(r, v) for r in cov]) for i, v in b.items()}
        else:
            nums = {i: sum(dot(v, w)**2 for w in b.values()) for i, v in b.items()}
        total = sum(nums.values())
        if step == 0 and total * (8*T)**2 < (initial * (8*T-1))**2:
            # Direct Frobenius witness for (D7) with k=1.
            out["rank_one_tail"] += 1
        prefix = ()
        for _ in range(T - t):
            for a in range(A):
                p = prefix + (a,)
                keys = [i for i in b if i[:len(p)] == p]
                mass = sum(norms[i] for i in keys)
                if mass and sum(nums[i] for i in keys) * e >= mass * total:
                    prefix = p
                    break
            else:
                raise AssertionError("no ratio-preserving letter")
        v = b[prefix]
        assert norms[prefix] and nums[prefix] * e >= norms[prefix] * total
        b = {i: subtract(u, v, dot(u, v)/norms[prefix]) for i, u in b.items()}
        change = e - sum(dot(u, u) for u in b.values())
        assert change == nums[prefix] / norms[prefix]
        out["column_steps"] += 1
    assert not any(any(v) for v in b.values())
    out["cuts"] += 1


def check(data, out):
    counts = Counter(data.values())
    images = list(counts)
    weights = list(counts.values())
    one = [F(1)] * len(images)

    def inner(u, v):
        return sum(a * b * w for a, b, w in zip(u, v, weights))

    for target in images:
        out["targets"] += 1
        basis = []
        y = one
        first = True
        for _ in range(len(images) + 1):
            # The next compact test is the previous exact residual.
            h = y
            for x, z in product(range(N), repeat=2):
                v = [a * ((q[x] == z) - (target[x] == z)) for q, a in zip(images, h)]
                for u, norm in basis:
                    v = subtract(v, u, inner(v, u)/norm)
                if any(v):
                    norm = inner(v, v)
                    basis.append((v, norm))
                    y = subtract(y, v, inner(y, v)/norm)
            assert y[images.index(target)] == 1
            assert inner(y, one) == inner(y, y) >= counts[target]
            assert inner(y, h) == inner(y, y)
            coeff = [a*b*w/inner(y, h) for a, b, w in zip(y, h, weights)]
            for x, z in product(range(N), repeat=2):
                assert sum(c for q, c in zip(images, coeff) if q[x] == z) == (target[x] == z)
                out["signed_entries"] += 1
            if W**2 * inner(y, h)**2 >= inner(y, y) * inner(h, h):
                assert sum(map(abs, coeff)) <= W
                out["passes"] += 1
                break
            assert inner(y, y) < (1 - F(1, W**2)) * inner(h, h)
            out["shrinks"] += 1
            if first:
                first = False
                for t in range(1, T):
                    m = {}
                    for d, q in data.items():
                        m.setdefault(d[t:], []).append(y[images.index(q)])
                    suffix_checks(m, t, out)
        else:
            raise AssertionError("projection did not stop")


if __name__ == "__main__":
    result = Counter()
    check({d: endpoint(d) for d in product(range(A), repeat=T)}, result)
    print(json.dumps(result, sort_keys=True, indent=2))
