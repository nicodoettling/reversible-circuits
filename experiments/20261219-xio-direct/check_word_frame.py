"""Q191. Affine frames and the exact fourth energy of a Toffoli step."""

from collections import Counter, deque
from itertools import combinations
import json


def dot(x, y):
    return (x & y).bit_count() & 1


def walsh(signs):
    a = list(signs)
    h = 1
    while h < len(a):
        for j in range(0, len(a), 2*h):
            for i in range(j, j+h):
                a[i], a[i+h] = a[i]+a[i+h], a[i]-a[i+h]
        h *= 2
    return a


def energy(values):
    return sum(x**4 for x in values)


def rotate(c, a, b, v):
    out = list(c)
    diff = 0
    for i in range(len(c)):
        if not dot(i, v) or i > min(i ^ a, i ^ b, i ^ a ^ b):
            continue
        indices = [i, i ^ a, i ^ b, i ^ a ^ b]
        x, y, z, t = block = [c[j] for j in indices]
        total = sum(block)
        assert not total % 2
        for index, value in zip(indices, reversed(block)):
            out[index] = total//2 - value
        diff += 3*(sum(w*w for w in block)**2 - 2*energy(block) - 8*x*y*z*t)
    assert 4*(energy(out)-energy(c)) == diff
    return out


def moves(n, shear):
    # One basis per two-dimensional plane; offsets only change the affine factor.
    d = 1 << (n-int(shear))
    for a, b in combinations(range(1, d), 2):
        if b < a ^ b:
            for v in range(1, 1 << n):
                if not dot(a, v) and not dot(b, v):
                    yield a, b, v


def permute_bool(mask, perm, offset):
    return offset ^ sum(1 << i for i, j in enumerate(perm) if mask >> j & 1)


def affine_orbits(n, shear):
    d = 1 << (n-int(shear))
    wires = [1 << i for i in range(n-int(shear))]
    actions = [([x ^ a for x in range(d)], 0) for a in wires]
    actions += [([x ^ (a if x & b else 0) for x in range(d)], 0)
                for a in wires for b in wires if a != b]
    if shear:
        actions += [(range(d), sum(1 << x for x in range(d) if x & a))
                    for a in wires]
        actions.append((range(d), (1 << d)-1))
    owner = {}
    for mask in range(1 << d):
        if mask in owner or (not shear and mask.bit_count() != d//2):
            continue
        owner[mask] = mask
        todo = [mask]
        while todo:
            u = todo.pop()
            for perm, offset in actions:
                v = permute_bool(u, perm, offset)
                if v not in owner:
                    owner[v] = mask
                    todo.append(v)
                assert owner[v] == mask
    return owner


def graph(n, shear):
    size = 1 << n
    d = size >> int(shear)
    owner = affine_orbits(n, shear)
    counts = Counter(owner.values())
    costs, graph = {}, {}
    trials = 0
    for m in sorted(counts):
        f = [1-2*(m >> i & 1) for i in range(d)]
        if shear:
            f += [-x for x in f]
        c = walsh(f)
        assert c[0] == 0 and sum(x*x for x in c) == size**2
        costs[m] = energy(c)
        graph[m] = set()
        for a, b, v in moves(n, shear):
            shifted = [f[x ^ (v if dot(a, x) and dot(b, x) else 0)]
                       for x in range(size)]
            assert rotate(c, a, b, v) == walsh(shifted)
            code = sum((x < 0) << i for i, x in enumerate(shifted[:d]))
            if shear:
                assert shifted[d:] == [-x for x in shifted[:d]]
            graph[m].add(owner[code])
            trials += 1
    assert all(m in graph[j] for m in graph for j in graph[m])

    def label(m):
        return m.bit_count() % 2 if shear else 0

    assert all(label(m) == label(j) for m in graph for j in graph[m])
    peaks = {s: max(costs[m] for m in graph if label(m) == s)
             for s in {label(m) for m in graph}}

    def distances(strict, allow_drop):
        dist = {m: 0 for m in graph if costs[m] == peaks[label(m)]}
        q = deque(dist)
        while q:
            m = q.popleft()
            for j in graph[m]:
                if j not in dist and (allow_drop or costs[j]+int(strict) <= costs[m]):
                    dist[j] = dist[m]+1
                    q.append(j)
        return dist

    exact = distances(False, True)
    assert len(exact) == len(graph)
    result = {"n": n, "shear": shear, "functions": len(owner),
              "orbits": len(graph), "gate_checks": trials,
              "max_distance_to_peak": max(exact.values()),
              "energy_numerators": peaks, "energy_denominator": size**4}
    for key, dist in (("strict", distances(True, False)),
                      ("nondecreasing", distances(False, False))):
        result[key] = {"unreached": sum(counts[m] for m in graph if m not in dist),
                       "max_extra": max(t-exact[m] for m, t in dist.items()),
                       "first_missing": min((m for m in graph if m not in dist), default=None)}
    return result


if __name__ == "__main__":
    print(json.dumps([graph(4, False), graph(5, True)], indent=2, sort_keys=True))
