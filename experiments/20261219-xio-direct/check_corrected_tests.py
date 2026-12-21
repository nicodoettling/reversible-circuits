"""Exact finite reference checks for Q206, enumerating the small path space."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from json import dumps


def dot(x, y):
    return sum(a * b for a, b in zip(x, y))


def norm(x):
    return dot(x, x)


def mul(x, y):
    return [a * b for a, b in zip(x, y)]


def subtract(x, y, t=1):
    return [a - t * b for a, b in zip(x, y)]


def residual(x, basis):
    for u, u2 in basis:
        a = dot(u, x)
        if a:
            x = subtract(x, u, F(a, u2))
    return x


def extend(basis, x):
    u = residual(x, basis)
    u2 = norm(u)
    if u2:
        basis.append((u, u2))


def projected(x, basis):
    return subtract(x, residual(x, basis))


def zero_space(generators, zeroes, score, depth, old=()):
    basis = list(old)
    for g in generators:
        for i in range(depth):
            for r in zeroes:
                extend(basis, mul(g, r))
            g = mul(g, score)
    return basis


def gate(x, letter):
    # Blank, NOT, two CNOTs and two positive Toffolis. Bit 0 is the readout.
    if not letter:
        return x
    t, controls = ((0, 0), (0, 2), (2, 1), (0, 12), (1, 5))[letter - 1]
    return x ^ (int((x & controls) == controls) << t)


def evaluate(x, path):
    for letter in path:
        x = gate(x, letter)
    return x


def panel_data(paths, witness):
    # Only for constructing a finite input; the projection uses the pairs.
    p = [evaluate(x, witness) for x in range(16)]
    left = [x for x in range(16) if p[x] % 2 == 0]
    right = [x for x in range(16) if p[x] % 2 == 1][::-1]
    pairs = list(zip(left[:7], right[:7]))
    zeroes = [[int((evaluate(x, w) ^ evaluate(y, w)) % 2 == 0)
               for w in paths] for x, y in pairs]
    score = []
    for j, w in enumerate(paths):
        signs = [(1 - 2 * (evaluate(x, w) % 2), 1 - 2 * (evaluate(y, w) % 2))
                 for x, y in pairs]
        mu = F(sum(a + b for a, b in signs), 2 * len(pairs))
        s = mu ** 2 - F(sum(a * b for a, b in signs), len(pairs))
        assert -1 <= s <= 1
        assert (s == 1) == all(not r[j] for r in zeroes)
        score.append(s)
    zeroes.append([1 - s for s in score])
    return score, zeroes


def prefix_exit(paths, h, score, k):
    squares = [a*a for a in h]
    power = [s ** (2*k) for s in score]

    def ratio(indices):
        return F(sum(power[i] * squares[i] for i in indices),
                 sum(squares[i] for i in indices))

    alive = list(range(len(paths)))
    start = current = ratio(alive)
    for pos in range(len(paths[0])):
        groups = [[i for i in alive if paths[i][pos] == a] for a in range(6)]
        alive = max((g for g in groups if any(squares[i] for i in g)), key=ratio)
        assert ratio(alive) >= current
        current = ratio(alive)
    i, = alive
    assert power[i] == current >= start
    return score[i]


def check_cuts(y, width):
    # Explicit unrounded nested prefix projections. The final block is one letter.
    z = y
    retention = F(1)
    for t in (1, 2):
        step = 6 ** (3 - t)
        columns = [z[i::step] for i in range(step)]
        basis = []
        for _ in range(width):
            vectors = [residual(col, basis) for col in columns]
            active = [v for v in vectors if norm(v)]
            if not active:
                break
            def decrease(v):
                return F(sum(dot(r, v) ** 2 for r in vectors), norm(v))
            chosen = max(active, key=decrease)
            assert decrease(chosen) * sum(norm(v) for v in active) >= sum(
                dot(u, v) ** 2 for u in active for v in active)
            extend(basis, chosen)
        projected_columns = [projected(col, basis) for col in columns]
        new = [x for row in zip(*projected_columns) for x in row]
        retention *= F(norm(new), norm(z))
        z = new
        assert dot(z, y) == norm(z) == retention * norm(y)
    return z, retention


def check(witness, k):
    paths = list(product(range(6), repeat=3))
    one = [1] * len(paths)
    score, zeroes = panel_data(paths, witness)
    small = zero_space([one], zeroes, score, k)
    full = zero_space([one], zeroes, score, 2*k)
    y = residual(one, full)
    assert norm(y) == sum(y) >= 1
    assert all(value == 1 for value, s in zip(y, score) if s == 1)
    assert not any(dot(y, r) for r, _ in full)
    power = [s ** k for s in score]
    yk = residual(one, small)
    assert norm(y) <= norm(mul(yk, power))
    counts = Counter()
    best_raw = best_clean = F(0)
    for pos in range(3):
        for a in range(6):
            g = [int(w[pos] == a) for w in paths]
            v = residual(g, small)
            if not norm(v):
                continue
            assert dot(y, g) == dot(y, v)
            raw = F(dot(y, g)**2, norm(y)*norm(g))
            clean = F(dot(y, v)**2, norm(y)*norm(v))
            assert raw <= clean <= 1
            best_raw, best_clean = max(best_raw, raw), max(best_clean, clean)
            counts["improved"] += int(clean > raw)
            counts["exit_tests"] += 1
            prefix_exit(paths, v, score, k)
            # Verify the reserve: (1-S^k)(v-g) is an OLD null term.
            diff = subtract(v, g)
            assert not any(residual(subtract(diff, mul(power, diff)), full))
            # The actual energy after adding g is bounded via this one new direction.
            added = subtract(v, mul(power, v))
            extended = list(full)
            extend(extended, added)
            after = residual(one, extended)
            assert norm(after) <= norm(y)
            assert all(value == 1 for value, s in zip(after, score) if s == 1)
            if clean > 0 and norm(mul(power, v)) * 4 <= clean * norm(v):
                assert norm(after) <= (1 - clean / 16) * norm(y)
                counts["strong_updates"] += 1

    # A controlled stress case: a known zero term can obscure all raw overlap.
    augmented = subtract(y, zeroes[0], -1024)
    restored = residual(augmented, small)
    assert restored == y
    assert F(dot(y, augmented)**2, norm(y)*norm(augmented)) < F(1, 1024)
    for width in (1, 2):
        compressed, retained = check_cuts(y, width)
        assert 0 < retained <= 1
        v = residual(compressed, small)
        assert dot(v, y)**2 >= retained * norm(v) * norm(y)
        counts["cut_chains"] += 1
    return dict(witness=witness, k=k, paths=len(paths), exact=score.count(1),
                ranks=[len(small), len(full)], raw_max=float(best_raw),
                corrected_max=float(best_clean), **counts)


def rare_path_check():
    # A finite score-law fixture, not the full gate alphabet. Each class consists
    # of 16 cyclic rotations, repeated 64 times. By symmetry, projection onto
    # all pair equations reduces to the one invariant equation at each power.
    scores = [F(-1, 4), F(0), F(1, 4)]
    for s in scores:
        bad = int(8 * (1 - s))
        edges = [(1, 1)] * (bad // 2) + [(-1, -1)] * (bad // 2)
        edges += [(1, -1)] * (16 - bad)
        assert sum(a+b for a, b in edges) == 0
        assert -F(sum(a*b for a, b in edges), 16) == s
        assert all(sum(edges[(e+i) % 16][0] == edges[(e+i) % 16][1]
                       for i in range(16)) == bad for e in range(16))
    # Work in isometric class coordinates scaled by sqrt(multiplicity).
    score = scores + [F(1)]
    one = [32, 32, 32, 1]
    g = [0, 32, 0, 0]
    zero = subtract(one, mul(one, score))
    small = []
    extend(small, zero)
    full = list(small)
    extend(full, mul(zero, score))
    y = residual(one, full)
    v = residual(g, small)
    raw = F(dot(y, g)**2, norm(y)*norm(g))
    clean = F(dot(y, v)**2, norm(y)*norm(v))
    tau = F(3, 8)
    assert raw < 4*tau**2 < clean
    assert norm(mul(v, score)) < tau**2 * norm(v)
    # Check the whole space with both old and new tests, not just v.
    b = residual(one, small)
    def gap(a, b):
        return tau**2 * dot(a, b) - dot(mul(score, a), mul(score, b))
    assert gap(b, b) > 0 and gap(v, v) * gap(b, b) > gap(b, v)**2
    extended = list(full)
    extend(extended, subtract(g, mul(score, g)))
    target = residual(one, extended)
    assert target == [0, 0, 0, 1]
    assert norm(target) <= (1 - tau**2/4) * norm(y)
    return dict(raw=str(raw), corrected=str(clean), threshold=str(4*tau**2),
                before=str(norm(y)), after=str(norm(target)), paths=3073)


if __name__ == "__main__":
    cases = [check(w, k) for w in ((3, 5, 2), (4, 3, 2)) for k in (1, 2)]
    print(dumps(dict(cases=cases, rare=rare_path_check()),
                sort_keys=True, indent=2))
