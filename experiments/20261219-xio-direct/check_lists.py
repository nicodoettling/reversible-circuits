"""Finite record identities in Q111-Q112, with deterministic artificial menus."""

from collections import Counter
from itertools import product
import json


def inv(p):
    u = [None] * len(p)
    for x, y in enumerate(p):
        assert u[y] is None
        u[y] = x
    return tuple(u)


def tau(x, i, j, a, J, shear):
    t, l = divmod(x, J)
    return J*(t ^ a ^ (shear & (l ^ i))) + (l ^ i ^ j)


def pair_checks(stats, variant, shear, misses):
    J = 8
    domain = range(J*J)
    A = tuple(x ^ 2 for x in domain)
    B = tuple(x ^ 3 if x % J < 6 else x ^ 2 for x in domain)
    P = tuple(A[x] if x//J % 3 == 0 else B[x] for x in domain)
    if misses:
        P = tuple(4 if y == 0 else 0 if y == 4 else y for y in P)
    ai, bi, pi = inv(A), inv(B), inv(P)
    S = [{A[x], B[x]} for x in domain]

    def read(x, j):
        i = x % J
        y = A[x]
        def f(u):
            return P[tau(u, i, j, 0, J, shear)]
        left, right = f(ai[y]), f(bi[y])
        if variant == 1 or (variant == 2 and i % 2):
            left = right = f(pi[y])
        z = tau(x, i, j, 0, J, shear)
        return [v for v in (left, right) if v in S[z]]

    bad = set()
    for x in domain:
        y = A[x]
        x2 = bi[y]
        if P[x] not in S[x] or y not in S[pi[y]]:
            bad.add(x)
        for j in range(J):
            z, z2 = (tau(u, x % J, j, 0, J, shear) for u in (x, x2))
            if P[z] not in S[z] or P[z2] not in S[z2] or (x != x2 and S[z] & S[z2]):
                bad.add(x)
    for t in range(J):
        block = range(t*J, (t+1)*J)
        cursor = None
        for anchor in block:
            if all(read(anchor, j) == [P[t*J+j]] for j in range(J)):
                cursor = anchor
                break
        for x in block:
            if cursor is None:
                val = A[x] if any(len(read(x, j)) == 2 for j in range(J)) else B[x]
                stats["pair_direct"] += 1
            else:
                val = read(cursor, x % J)[0]
                stats["pair_reference"] += 1
            assert val == P[x] or x in bad
            stats["pair_misses"] += int(val != P[x])
    stats["pair_cases"] += 1


def list_checks(stats, q, variant, shear, damaged):
    J = 8
    points = range(J*J)
    slots = range(J)
    maps = list(product(slots, slots, slots))
    P = tuple(x ^ ((x//J) % q) for x in points)
    menus = [tuple(x ^ j for x in points) for j in range(q)]
    inverses = [inv(f) for f in menus]
    S = [set(f[x] for f in menus) for x in points]
    if damaged:
        S[0].discard(P[0])
    # Each composite menu is a union of genuine maps P tau A_i, or just P tau P.
    # Masked variations are allowed in the induction; perturb one query deliberately.
    def C(x, key):
        modes = S[x] if variant == 0 or (variant == 2 and x//J % 2) else (P[x],)
        vals = {P[tau(y, *key, J, shear)] for y in modes}
        if damaged and x == 9 and key == maps[-1]:
            return {P[tau(P[x], *key, J, shear)] ^ 1}
        return vals

    direct, good, refs = {}, set(), {}
    limit = (q+1)//2
    for x in points:
        clean = P[x] in S[x]
        surviving = S[x].copy()
        for key in maps:
            current = C(x, key)
            assert 0 < len(current) <= q
            observed = set()
            for y in S[x]:
                target = tau(y, *key, J, shear)
                if observed & S[target]:
                    clean = False
                observed.update(S[target])
                if P[target] not in S[target] or P[target] not in current:
                    if y == P[x]:
                        clean = False
                if not S[target] & current:
                    surviving.discard(y)
        direct[x] = surviving if 1 <= len(surviving) <= limit else {min(S[x])}
        if not clean:
            continue
        good.add(x)
        assert P[x] in surviving
        if len(surviving) <= limit:
            stats["low_survival"] += 1
            continue
        stats["high_survival"] += 1
        b = next(b for b, m in enumerate(menus) if m[x] == P[x])
        t, i = divmod(P[x], J)
        for a in slots:
            refs.setdefault(t ^ a, (a, i, b))
            for j in slots:
                v = (t ^ a)*J+j
                kept = S[v] & C(x, (i, j, a))
                assert P[v] in kept and len(kept) <= q-len(surviving)+1 <= limit
                stats["intersections"] += 1
    for v in points:
        u, j = divmod(v, J)
        if u in refs:
            a, i, b = refs[u]
            y = tau(v, j, i, a, J, shear)
            x = inverses[b][y]
            assert x in good and P[x] == y and tau(y, i, j, a, J, shear) == v
            chosen = S[v] & C(x, (i, j, a))
            assert P[v] in chosen
            stats["recovered_references"] += 1
        else:
            chosen = direct[v]
            assert P[v] in chosen or v not in good
            stats["direct_lists"] += 1
        assert 1 <= len(chosen) <= limit
    stats["good_sources"] += len(good)
    stats["excluded_sources"] += len(points) - len(good)
    stats["list_cases"] += 1


def spread_checks(stats):
    for shifts in ((0, 1, 2, 4), (0, 1, 2, 3, 5, 5, 6), tuple(range(8))):
        bias = max(abs(sum(1-2*((a & u).bit_count() % 2) for a in shifts)) for u in range(1,8))
        for mask in range(256):
            subset = [i for i in range(8) if mask >> i & 1]
            uncovered = 8-len({x ^ a for x in subset for a in shifts})
            assert len(subset)*uncovered*len(shifts)**2 <= 64*bias**2
            stats["spread_checks"] += 1


if __name__ == "__main__":
    stats = Counter()
    for args in product(range(3), (0, 7), (False, True)):
        pair_checks(stats, *args)
    for args in product(range(2, 7), range(3), (3, 7), (False, True)):
        list_checks(stats, *args)
    spread_checks(stats)
    print(json.dumps(dict(stats), sort_keys=True, indent=2))
