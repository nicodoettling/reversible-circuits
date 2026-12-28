"""Exact finite tests of the two-promise truth-table argument."""
import itertools as it
import json
from collections import Counter, defaultdict
from fractions import Fraction
from math import comb, factorial

from check_endpoint import apply, gate, report, tables


def chi(q, n):
    if len(set(q)) == 4:
        return sum(x > y for x, y in it.combinations(q, 2)) % 2
    return int(q[0][-1] < n//2)


def match(q, n):
    if len(set(q)) == 4:
        return (q[1], q[0], q[2], q[3])
    return tuple(gate(*((i+n//2) % n for i in g)) for g in q)


def check_all():
    n = 4
    bits = tables(n)
    gates = [gate(u, v, t) for t in range(n)
             for u, v in it.combinations(range(n), 2) if t != u and t != v]
    groups = defaultdict(list)
    counts = Counter()
    for q in it.product(gates, repeat=4):
        b = chi(q, n)
        m = match(q, n)
        assert chi(m, n) != b and match(m, n) == q
        counts[len(set(q)) == 4, b] += 1
        groups[apply(q, bits)].append(q)
    order = [0, 0]
    assign = Fraction(0)
    for group in groups.values():
        na = sum(chi(q, n) for q in group)
        nb = len(group) - na
        order[0] += na**2 + nb**2
        order[1] += 2 * na * nb
        assign += Fraction(2*na*nb, len(group))
    assert sum(counts.values()) == len(gates)**4
    assert all(counts[t, 0] == counts[t, 1] for t in (True, False))
    assert sum(order) == sum(len(g)**2 for g in groups.values())
    report("small exact classes", n=n, d=len(gates), classes=len(groups),
           distinct_per_color=counts[True, 1], repeats_per_color=counts[False, 1],
           order_pairs=order, flip_probability=str(assign / len(gates)**4))


def check_disjoint():
    n = 12
    bits = tables(n)
    target = (2, 5, 8, 11)
    q = tuple(gate(t-2, t-1, t) for t in target)
    perm = apply(q, bits)
    count = 0
    # For every possible order of the changed coordinates, force the final
    # value of each newly touched coordinate. Try ALL allowed controls.
    for order in it.permutations(target):
        live = bits
        for t in order:
            choices = []
            for a, b in it.combinations(range(n), 2):
                if t in (a, b):
                    continue
                count += 1
                if live[t] ^ live[a] & live[b] == perm[t]:
                    choices.append(gate(a, b, t))
            assert choices == [gate(t-2, t-1, t)]
            live = apply(choices, live)
        assert live == perm
    family = sorted(it.permutations(q))
    left = [a for a in family if not chi(a, n)]
    assert len(left) == 12
    choices = 0
    for m, f, swap in it.product(range(2), repeat=3):
        wins = [0, 0]
        for x, y in it.product(left, family):
            obs = []
            for bit in (f, 1-f):
                a = match(x, n) if (bit ^ m) else x
                slots = (y, a) if swap else (a, y)
                vals = tuple(chi(w, n) for w in slots)
                residual = tuple(b ^ bit for b in vals)
                assert residual[swap] == m
                if bit == f:
                    wins[residual[1-swap]] += 1
                obs.append(vals)
                choices += 1
            assert tuple(i for i in (0, 1) if obs[0][i] != obs[1][i]) == (swap,)
        assert wins[0] == wins[1] == len(left)*len(family)//2
    report("one disjoint product", n=n, family=len(family),
           candidate_gates=count, states_per_comparison=1 << n,
           residual_instances=choices, fair_wrong_slot=True)


def check_interpolation():
    # Binary witness of the m-wise property: affine polynomials over GF(4).
    def multiply(x, y):
        p = x*(y & 1) ^ ((x << 1) if y & 2 else 0)
        return p ^ (7 if p >= 4 else 0)

    lists = [tuple(multiply(a,x)^b for x in range(4))
             for a, b in it.product(range(4), repeat=2)]
    pairs = 0
    for i, j in it.combinations(range(4), 2):
        for h in it.product(range(4), repeat=2):
            assert len({(f[i]^h[0], f[j]^h[1]) for f in lists}) == 16
            pairs += 1
    # Check fair-sign scoring for every score on a four-atom alphabet.
    tested = 0
    for f in it.product(range(2), repeat=4):
        for obs in range(4):
            q = f[obs]-f[obs^1]
            for i in (0, 1):
                sign = sum((-1)**b * (2*f[obs^b^i]-1) for b in (0, 1))
                assert sign == 2*(-1)**i*q
                tested += 1
    report("two independent polynomial rows", polynomials=len(lists),
           masked_panel_tests=pairs, signed_payoff_tests=tested)


if __name__ == "__main__":
    check_all()
    check_disjoint()
    check_interpolation()
