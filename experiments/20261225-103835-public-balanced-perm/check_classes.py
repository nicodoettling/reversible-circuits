"""Exact finite checks for classes.tex. No randomness or external dependencies."""
from collections import Counter
from fractions import Fraction as F
from itertools import product, permutations
from math import comb
import json


def row(test, **fields):
    print(json.dumps(dict(test=test, **fields), sort_keys=True))


def check_template():
    # A toy placement with a balanced image. On label one reverse the names.
    # Both orientations use all publicly visible keys, including identical references.
    totals = [0, 0]
    for names in permutations(range(4)):
        chi = {y: j // 2 for j, y in enumerate(names)}
        def J(x, u):
            return names[2 * chi[x] + (u ^ (x & 1))]
        def mask(a, w, y):
            return w ^ (y & 1)
        def enc(a, w, y):
            return (4 * w + y) ^ (7 * a)
        def record(a, r):
            v = r ^ (7 * a)
            return v >> 1
        images = set()
        for x0, x1 in product(range(4), repeat=2):
            if chi[x0] == chi[x1]:
                continue
            c = Counter()
            for a, w, u, d, e, f in product(range(2), repeat=6):
                key = (x0, x1)[e] if d else names[2 * e]
                y = J(key, u)
                c[a, enc(a, w, y), e ^ mask(a, w, y), f] += 1
            case = chi[x0]
            assert set(c.values()) == {2 - case}
            totals[case] += 1
            if not case:
                images.add(frozenset(c))
                signs = Counter()
                for a, r, e, f in c:
                    signs[record(a, r)] += (-1)**(a + e * f)
                assert not any(signs.values())
        assert len(images) == 1
    row("public_template", permutations=24, yes=totals[1], no=totals[0],
        outputs=64, fixed_image_within_each_family=True)
    tests = 0
    for v in product(range(5), repeat=4):
        Q = [F(x, 4) for x in v]
        for i in [0, 1]:
            ans = F(1, 2) + sum(Q[2*i+j]-Q[2*j+i] for j in (0, 1))/4
            assert ans == F(1, 2) + (2*i-1)*(Q[2]-Q[1])/4
            tests += 1
    row("off_promise_cancellation", exact_probabilities=tests)


def check_balance():
    # Condition on every sequence of hit bits at small sizes, then sum by
    # multiplicity. For the larger size explicitly use the binomial theorem.
    for L in (2, 4, 8, 16, 32, 64):
        d = 2 * (L - 1)
        p0 = F(L-1, L)**d
        counts = [comb(d,j)*(L-1)**(d-j) for j in range(d+1)]
        assert counts[1] == 2*counts[0] and sum(counts) == L**d
        if d <= 14:
            by_hits = Counter()
            for flags in product(range(2), repeat=d):
                by_hits[sum(flags)] += (L - 1)**(d-sum(flags))
            assert [by_hits[i] for i in range(d+1)] == counts
        for outside in (False, True):
            for old in (0, 1):
                mass = Counter()
                for j, weight in enumerate(counts):
                    for mode in (0, 1):
                        for terminal, dark_coin in product(range(2), repeat=2):
                            if j == 0 and not outside:
                                actual = old
                            else:
                                actual = terminal
                            active = dark_coin if outside or not mode or j != 1 else actual != old
                            if active:
                                mass[actual] += weight
                assert dict(mass) == {0: 2*L**d, 1: 2*L**d}
        row("flag_counts", L=L, triples=d, p0=str(p0), ratio=2,
            full_bit_enumeration=d <= 14)


def check_physical_flags():
    # Tiny analogue with two selected triples. Evaluate both projections as
    # transition matrices on an actual four-word partition, plus the flag.
    # State 0 and 3 share one color. Integrate every path with exact fractions.
    def color(x):
        return int(x in (1, 2))
    def advance(pop, op, selected):
        if op == ".":
            return pop
        out = Counter()
        for (x, flag, hits, outside), p in pop.items():
            if op == "A":
                for fresh in (0,1):
                    out[x,fresh,hits,outside] += p / 2
            elif flag:
                for y in range(4):
                    if color(y) == color(x):
                        out[y,flag,hits,outside] += p / 2
            else:
                for y in range(4):
                    out[y,flag,hits + int(selected),outside or not selected] += p / 4
        return out
    paths = 0
    for lead, middle, tail in product(("", "D", "AD", "DA", ".D."), repeat=3):
        ops = lead+"AdA"+middle+"AdA"+tail
        for x, flag, mark, a in product(range(4), range(2), "AD", (0, 1)):
            law = Counter({(x,flag,0,False):F(1)})
            for op in (mark if a else "") + ops:
                law = advance(law, op.upper(), op == "d")
            selected = Counter()
            for (y,r,j,outside), p in law.items():
                selected[y,r] += p / 4
                if j == 1 and not outside:
                    selected[y,r] += p / 2 * int(color(x) != color(y))
                else:
                    selected[y,r] += p / 4
            assert len(selected) == 8 and set(selected.values()) == {F(1,16)}
            paths += 1
    row("two_projections", schedule_patterns=125, start_and_label_cases=paths,
        L=2, terminal_states=8, selected_mass_per_state="1/16")


def check_grouping():
    for n in range(2, 9):
        q = 2**n
        N = 8*q
        bad = N // (4*q)
        pairs = set()
        ref = q // 2
        for g in range(2*bad):
            for y in range(q):
                if y == ref:
                    schedule, mode = divmod(g, 2)
                else:
                    schedule = bad + g*(q-1) + y - int(y > ref)
                    mode = 0
                assert (schedule,mode) not in pairs
                pairs.add((schedule,mode))
                values = [int(y != ref and (y & 1) == v) for v in (0,1)]
                assert sum(values) == int(schedule >= bad)
        rest = set(product(range(N),range(2))) - pairs
        assert all(i >= bad for i,_ in rest)
        assert len(pairs) + len(rest) == 2*N
        row("grouped_schedules", width=n, schedules=N, bad=bad,
            grouped_pairs=len(pairs), singleton_pairs=len(rest))
    # For the actual parameters use the safe multiplicative Chernoff exponent.
    for n in (26,28,32,64,100,256):
        T = (2*n**4+5)**3
        L = 1 << ((T//1024).bit_length()-1)
        d = 2*(L-1)
        mu = F(T//3,64)
        assert mu > d and (mu-d)**2/(2*mu) > n+2
        assert T < 2048*L and L*1024 <= T
        row("actual_scale", n=n, attempts=T, L=L, selected=d, expected_triples=str(mu))


if __name__ == "__main__":
    check_template()
    check_balance()
    check_physical_flags()
    check_grouping()
