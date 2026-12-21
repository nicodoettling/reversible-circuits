"""Small permutation identities in Q140. No sampling or security tests."""
from itertools import permutations
import json


def compose(p, q):
    return tuple(p[i] for i in q)


def inverse(p):
    z = [None] * len(p)
    for i, j in enumerate(p):
        z[j] = i
    return tuple(z)


def distance(p):
    rest = set(range(len(p)))
    cycles = 0
    while rest:
        x = min(rest)
        cycles += 1
        while x in rest:
            rest.remove(x)
            x = p[x]
    return len(p) - cycles


def trace(p, k):
    out = list(range(len(p)))
    times = []
    for i in range(k):
        x = p[i]
        t = 1
        while x >= k:
            x = p[x]
            t += 1
        out[i] = x
        times.append(t)
    return tuple(out), times


def exhaustive(n):
    ident = tuple(range(n))
    count = edges = paired = tails = ties = changed = 0
    for p in permutations(ident):
        count += 1
        inv = inverse(p)
        prev = last_even = ident
        for k in range(n + 1):
            q, times = trace(p, k)
            assert trace(inv, k)[0] == inverse(q)
            assert sum(times) <= n
            for h in range(1, n + 1):
                misses = sum(t > h for t in times)
                assert misses * (h + 1) <= n
                tails += misses
            if k:
                if prev == q:
                    ties += 1
                else:
                    delta = compose(q, inverse(prev))
                    assert distance(delta) == 1
                    assert distance(q) == distance(prev) + 1
                    assert delta[k - 1] == q[k - 1]
                    edges += 1
                    if distance(q) % 2 == 0:
                        both = compose(q, inverse(last_even))
                        assert distance(both) == 2
                        assert sum(a != b for a, b in zip(q, last_even)) in (3, 4)
                        paired += 1
                        last_even = q
            prev = q
        assert prev == p
        if not distance(p) % 2:
            assert last_even == p
        if n <= 6:
            for a in range(n):
                for b in range(a):
                    adj = tuple(b if i == a else a if i == b else i for i in p)
                    for k in range(n + 1):
                        z = compose(trace(adj, k)[0], inverse(trace(p, k)[0]))
                        assert distance(z) <= 1
                        changed += 1
    return dict(n=n, permutations=count, insertions=edges, holds=ties,
                paired_steps=paired, late_returns=tails, lipschitz_checks=changed)


def circuit_paths():
    # On a three-bit set, use identity, bit flips, and the six CNOTs.
    ident = tuple(range(8))
    gates = [ident]
    for j in range(3):
        gates.append(tuple(x ^ (1 << j) for x in ident))
        for i in range(3):
            if i != j:
                gates.append(tuple(x ^ (((x >> i) & 1) << j) for x in ident))
    paths = {}
    tested = steps = simultaneous = shared = 0
    moved = {3: 0, 4: 0}
    for a in gates:
        for b in gates:
            for c in gates:
                chain = (ident, a, compose(b, a), compose(c, compose(b, a)))
                paths.setdefault(chain[-1], []).append(chain)
    for same in paths.values():
        for left in same:
            for right in same:
                tested += 1
                current = list(left)
                length = 0
                target = sum(distance(compose(x, inverse(y))) for x, y in zip(left, right))
                for i in (1, 2):
                    p = compose(right[i], inverse(left[i]))
                    for k in range(1, 9):
                        q, _ = trace(p, k)
                        updated = compose(q, left[i])
                        if distance(q) % 2 or updated == current[i]:
                            continue
                        delta = compose(updated, inverse(current[i]))
                        assert distance(delta) == 2
                        moved[sum(x != y for x, y in zip(updated, current[i]))] += 1
                        before = [compose(y, inverse(x)) for x, y in zip(current, current[1:])]
                        current[i] = updated
                        after = [compose(y, inverse(x)) for x, y in zip(current, current[1:])]
                        assert after[i - 1] == compose(delta, before[i - 1])
                        assert after[i] == compose(before[i], inverse(delta))
                        assert before[4 - 2 * i] == after[4 - 2 * i]
                        length += 1
                assert tuple(current) == right and length * 2 == target
                steps += length
                previous = list(left)
                tau = (1, 0, *range(2, 8))
                for j in range(8):
                    now = list(left)
                    changes = 0
                    for i in (1, 2):
                        p = compose(right[i], inverse(left[i]))
                        z, _ = trace(p, j + 1)
                        if distance(z) % 2:
                            z = compose(tau, z)
                        now[i] = compose(z, left[i])
                        delta = compose(now[i], inverse(previous[i]))
                        support = {v for v in ident if delta[v] != v}
                        assert len(support - {0, 1, j}) <= 1
                        assert distance(delta) in (0, 2)
                        changes += bool(support)
                    shared += changes == 2
                    simultaneous += 1
                    previous = now
                assert tuple(previous) == right
    return dict(pairs=tested, steps=steps, moved=moved,
                simultaneous=simultaneous, two_nontrivial=shared)


def corrected_parities():
    # 16 points, 2 supplied bits and 1 other address bit, b=1.
    # Pack parity of the contributions to all singleton bins into one integer.
    probes = collisions = 0
    for step in (1, 3, 5, 7, 9, 11, 13, 15):
        for offset in range(16):
            p = tuple((step * x + offset) % 16 for x in range(16))
            for k in range(17):
                truth, times = trace(p, k)
                approx = tuple(0 if x < k and times[x] > 1 else y
                               for x, y in enumerate(truth))
                collisions += len(set(approx)) < 16
                for j in range(4):
                    assert len({(a << 2) | (j ^ (q << 1))
                                for a in range(4) for q in range(2)}) == 8
                for a in range(4):
                    for q in range(2):
                        def value(x, y):
                            if y % 2 != q:
                                return 0
                            return (1 << y) | (1 << (16 + x))

                        target = found = 0
                        for j in range(4):
                            x = (a << 2) | (j ^ (q << 1))
                            found ^= value(x, approx[x])
                        for x, y in enumerate(truth):
                            if x >> 2 != a:
                                continue
                            target ^= value(x, y)
                            if y != approx[x]:
                                found ^= value(x, approx[x]) ^ value(x, y)
                        assert target == found
                        probes += 1
    return dict(contexts=probes, noninjective_tables=collisions)


if __name__ == "__main__":
    print(json.dumps(dict(sizes=[exhaustive(n) for n in range(1, 9)],
                          paths=circuit_paths(), corrections=corrected_parities()), indent=2))
