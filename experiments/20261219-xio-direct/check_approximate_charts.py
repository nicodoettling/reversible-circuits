"""Q43: finite checks of table identities, not of a distributional assumption."""

from collections import Counter
import json


def recover(rows, k):
    npts = len(rows)
    points = range(npts)
    pool = iter(sorted(set(range(2*npts)) - set(rows)))
    seen = set()
    h = []
    for z in rows:
        h.append(z if z not in seen else next(pool))
        seen.add(z)
    image = set(h)
    assert len(image) == npts
    # E=1. Use the first independent shifts, not the original ones.
    shifts = [0]
    for v in range(1, 2*npts):
        if v not in shifts and sum((z ^ v) in image for z in image) >= npts - 2:
            shifts += [w ^ v for w in shifts]
            if len(shifts) == 1 << k:
                break
    assert len(shifts) == 1 << k
    assert len({w % npts for w in shifts}) == len(shifts)
    orbits = sorted({min(x ^ w for w in shifts) for x in image})
    orbits.sort(key=lambda x: -sum((x ^ w) in image for w in shifts))
    selected = {x ^ w for x in orbits[:npts >> k] for w in shifts}
    assert len(selected - image) <= 2*k
    free = iter(sorted(selected - image))
    fixed = [z if z in selected else next(free) for z in h]
    inv = {z: i for i, z in enumerate(fixed)}
    assert len(inv) == npts
    assert sum(z % npts != i for i, z in enumerate(fixed)) <= 2+2*k
    actual, ideal = [], []
    for j in range(k):
        w = shifts[1 << j]
        a = [inv[z ^ w] for z in fixed]
        b = [x ^ (w % npts) for x in points]
        assert sum(u != v for u, v in zip(a, b)) <= 2*(2+2*k)
        actual.append(a)
        ideal.append(b)
    return actual, ideal, len(image - selected)


def types(graph):
    # Propagate root images in fixed color order; no arbitrary labeling.
    codes = set()
    components = set()
    for x in range(len(graph[0])):
        path = [x]
        seen = {x: 0}
        code = []
        for v in path:
            for a in graph:
                u = a[v]
                if u not in seen:
                    seen[u] = len(path)
                    path.append(u)
                code.append(seen[u])
        codes.add(tuple(code))
        components.add(frozenset(path))
    return len(codes), components


def check(k):
    npts, t = 16, 1
    pts = range(npts)
    # A single Toffoli. The outputs move in the first low direction.
    step = [x ^ int((x & 6) == 6) for x in pts]
    right = [[step[step[x] ^ v] for x in pts] for v in (2, 8)[:k]]
    stats = Counter()
    for low in ((0, 1, 2, 3), (2, 0, 3, 1)):
        def encode(x):
            return sum(((x >> i) & 1) << j for i, j in enumerate(low))
        for bit in (0, 1):
            # Two extra-row rules: one bilinear on the high bits, one zero.
            exact = [x + npts*bit*int((encode(x) & 12) == 12) for x in pts]
            for i in pts:
                for replacement in range(2*npts):
                    rows = exact.copy()
                    rows[i] = replacement
                    a, b, edits = recover(rows, k)
                    bad = {x for x in pts if any(g[x] != h[x] for g, h in zip(a, b))}
                    old, parts = types(b + right)
                    new, parts2 = types(a + right)
                    assert old <= npts >> k
                    assert max(map(len, parts)) <= 1 << (2*k+t)
                    damaged = 0
                    for part in parts:
                        if bad & part:
                            damaged += len(part)
                        else:
                            assert part in parts2
                    assert new <= old + damaged
                    assert damaged <= len(bad) * (1 << (2*k+t))
                    stats["examples"] += 1
                    stats["duplicates"] += len(set(rows)) != npts
                    stats["coset_repair"] += edits > 0
                    stats["changed_colors"] += bool(bad)
                    stats["more_types"] += new > old
    return dict(stats)


if __name__ == "__main__":
    print(json.dumps({k: check(k) for k in (1, 2)}, sort_keys=True, indent=2))
