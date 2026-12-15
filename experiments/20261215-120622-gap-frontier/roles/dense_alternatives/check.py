#!/usr/bin/env python3
"""Finite falsification checks for the tensorized instruction comparison."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations, product
from pathlib import Path
import hashlib
import json
import platform
import random
import subprocess
import time

HERE = Path(__file__).resolve().parent


def mul(p, q):
    return tuple(p[q[i]] for i in range(len(p)))


def inv(p):
    q = [0] * len(p)
    for i, j in enumerate(p):
        q[j] = i
    return tuple(q)


def transpositions(n):
    out = []
    for i, j in combinations(range(n), 2):
        p = list(range(n)); p[i], p[j] = p[j], p[i]
        out.append(tuple(p))
    return tuple(out)


def evaluate(word, n):
    p = tuple(range(n))
    for a in word:
        p = mul(p, a)
    return p


def right_move(word, i):
    w = list(word); a, b = w[i:i+2]
    w[i:i+2] = (b, mul(b, mul(a, b)))
    return tuple(w)


def inverse_move(word, i):
    w = list(word); a, b = w[i:i+2]
    w[i:i+2] = (mul(a, mul(b, a)), a)
    return tuple(w)


def last_to_front(word):
    stages = []
    w = word
    for i in range(len(word)-2, -1, -1):
        w = inverse_move(w, i); stages.append(w)
    assert w == word[-1:] + word[:-1]
    return stages


def square_right(word, gap):
    assert word[gap] == word[gap+1]
    w1 = inverse_move(word, gap+1)
    w2 = inverse_move(w1, gap)
    assert w2[gap:gap+3] == (word[gap+2], word[gap], word[gap])
    return (w1, w2)


def square_left(word, gap):
    assert word[gap] == word[gap+1]
    w1 = right_move(word, gap-1)
    w2 = right_move(w1, gap)
    assert w2[gap-1:gap+2] == (word[gap], word[gap], word[gap-1])
    return (w1, w2)


def finite_word_checks():
    rows = []
    for n, m in ((2, 0), (2, 2), (3, 3), (3, 4), (4, 4), (3, 6), (4, 6)):
        gates = transpositions(n); identity = tuple(range(n))
        words = [w for w in product(gates, repeat=m) if evaluate(w, n) == identity]
        shifts = 0; square_words = 0
        for w in words:
            if w:
                for z in last_to_front(w):
                    assert evaluate(z, n) == identity
                shifts += 1
            if m >= 2 and w[0] == w[1]:
                square_words += 1
                z = w
                for gap in range(m-2):
                    for z in square_right(z, gap):
                        assert evaluate(z, n) == identity
                for gap in range(m-2, 0, -1):
                    for z in square_left(z, gap):
                        assert evaluate(z, n) == identity
                assert z == w
        rows.append(dict(N=n, m=m, identity_words=len(words), literal_rotations=shifts,
                         square_roundtrips=square_words))
    return rows


def endpoint(n, cycles):
    p = list(range(n))
    for cyc in cycles:
        for a, b in zip(cyc, cyc[1:] + cyc[:1]):
            p[a] = b
    return tuple(p)


def psd_ldl(matrix):
    a = [list(row) for row in matrix]
    pivots = []
    for k in range(len(a)):
        q = a[k][k]; pivots.append(q)
        assert q >= 0
        if not q:
            assert all(a[i][k] == 0 for i in range(k+1, len(a)))
            continue
        for i in range(k+1, len(a)):
            for j in range(i, len(a)):
                a[j][i] = a[i][j] = a[i][j] - a[i][k]*a[j][k]/q
    return pivots


def local_triple_certificates():
    rows = []
    cases = [(n, ((0, 1),)) for n in range(3, 9)]
    cases += [(4, ((0, 1, 2, 3),)), (5, ((0, 1, 2), (3, 4))),
              (6, ((0, 1), (2, 3), (4, 5)))]
    for n, cyc in cases:
        gates = transpositions(n); gate_set = set(gates); g = endpoint(n, cyc)
        full = [[int(mul(a, mul(g, b)) in gate_set) for b in gates] for a in gates]
        row_ids = [i for i, row in enumerate(full) if sum(row)]
        col_ids = [j for j in range(len(gates)) if sum(row[j] for row in full)]
        a = [[F(full[i][j]) for j in col_ids] for i in row_ids]
        r = [sum(row) for row in a]
        c = [sum(row[j] for row in a) for j in range(len(col_ids))]
        k = len(r)
        gram = [[F(4, 9)*r[i]*int(i == j) - sum(a[i][t]*a[j][t]/c[t]
                  for t in range(len(c))) for j in range(k)] for i in range(k)]
        # Basis vectors e_i - (r_i/r_last)e_last have weighted mean zero.
        b = [[gram[i][j] - r[i]/r[-1]*gram[-1][j]
              - r[j]/r[-1]*gram[i][-1]
              + r[i]*r[j]/(r[-1]*r[-1])*gram[-1][-1]
              for j in range(k-1)] for i in range(k-1)]
        pivots = psd_ldl(b)
        rows.append(dict(N=n, cycles=cyc, feasible_outer_gates=k,
                         fiber_size=int(sum(r)), ldl_pivots=[str(x) for x in pivots]))
    return rows


class Instructions:
    def __init__(self, n):
        self.n = n; self.gates = transpositions(n); self.perms = tuple(permutations(range(n)))
        self.pid = {p: i for i, p in enumerate(self.perms)}
        self.gid = {g: i for i, g in enumerate(self.gates)}
        self.even = [i for i, p in enumerate(self.perms)
                     if sum(p[a] > p[b] for a in range(n) for b in range(a+1, n)) % 2 == 0]
        self.instructions = tuple(product(range(n), range(n), range(len(self.gates))))
        self.maps = []; self.steps = []
        for i, j, eta in self.instructions:
            maps = []; steps = []
            for p in self.perms:
                x = p.index(i)
                if x == j:
                    gate = self.gates[eta]
                else:
                    g = list(range(n)); g[x], g[j] = g[j], g[x]; gate = tuple(g)
                maps.append(self.pid[mul(p, gate)]); steps.append(self.gid[gate])
            self.maps.append(tuple(maps)); self.steps.append(tuple(steps))
        pair_product = {}
        for a, b in product(range(len(self.gates)), repeat=2):
            pair_product.setdefault(mul(self.gates[a], self.gates[b]), (a, b))
        pair_product[tuple(range(n))] = (0, 0)
        self.connectors = {}
        for p, q in product(range(len(self.perms)), repeat=2):
            rel = mul(inv(self.perms[p]), self.perms[q])
            if rel in pair_product:
                self.connectors[p, q] = pair_product[rel]

    def apply(self, seq, p):
        decks = [p]; gates = []
        for s in seq:
            gates.append(self.steps[s][p]); p = self.maps[s][p]; decks.append(p)
        return tuple(gates), tuple(decks)

    def sync(self, seq):
        images = {self.apply(seq, p)[1][-1] for p in self.even}
        return len(images) == 1

    def closed(self, seq):
        roots = [p for p in self.even if self.apply(seq, p)[1][-1] == p]
        assert len(roots) == 1
        return self.apply(seq, roots[0])

    def physical_route(self, seq, alt, j):
        L = len(seq); h = 2*(L//4)
        seq2 = list(seq); seq2[j] = alt; seq2 = tuple(seq2)
        opposite = seq[h:] if j < h else seq[:h]
        assert self.sync(opposite)
        old, old_decks = self.closed(seq); new, new_decks = self.closed(seq2)
        root = 0 if j < h else h
        assert old_decks[root] == new_decks[root]
        oldw = tuple(self.gates[a] for a in old)
        neww = tuple(self.gates[a] for a in new)
        w = (self.gates[0],)*2 + oldw
        stages = [w]
        for gap in range(root):
            for w in square_right(w, gap): stages.append(w)
        gap = root
        order = list(range(root, L)) + list(range(root))
        for offset, index in enumerate(order):
            if gap == L and index == 0:
                for _ in range(2):
                    for w in last_to_front(w): stages.append(w)
                gap = 0
            con = self.connectors[new_decks[index+1], old_decks[index+1]]
            triple = (neww[index], self.gates[con[0]], self.gates[con[1]])
            assert evaluate(w[gap:gap+3], self.n) == evaluate(triple, self.n)
            w = w[:gap] + triple + w[gap+3:]; stages.append(w); gap += 1
        assert w[gap] == w[gap+1] == self.gates[0]
        while gap:
            for w in square_left(w, gap): stages.append(w)
            gap -= 1
        assert w == (self.gates[0],)*2 + neww
        identity = tuple(range(self.n))
        for z in stages:
            assert len(z) == L+2 and evaluate(z, self.n) == identity
        assert len(stages)-1 <= 9*(L+2)
        return len(stages)-1


def random_coordinate_routes():
    rows = []
    for n in (3, 4):
        model = Instructions(n); r = len(model.instructions)
        for seed in (1901, 2909, 3911):
            rng = random.Random(seed); accepted = 0; attempts = 0; max_steps = 0
            while accepted < 250:
                seq = tuple(rng.randrange(r) for _ in range(4)); j = rng.randrange(4)
                opposite = seq[2:] if j < 2 else seq[:2]
                attempts += 1
                if not model.sync(opposite): continue
                max_steps = max(max_steps, model.physical_route(seq, rng.randrange(r), j))
                accepted += 1
            rows.append(dict(N=n, core_length=4, seed=seed, checked_neighbors=accepted,
                             attempts=attempts, maximum_route_steps=max_steps))
    return rows


def exact_coordinate_density():
    # All S_3 length-four strings, all independent replacements at j=0,
    # with the second half synchronized. Count every main splice exactly.
    a = Instructions(3); r = len(a.instructions); d = len(a.gates); H = len(a.even)
    good = []
    for s2, s3 in product(range(r), repeat=2):
        if a.sync((s2, s3)):
            root = a.maps[s3][a.maps[s2][a.even[0]]]
            good.append((s2, s3, root))
    counts = [Counter() for _ in range(5)]
    for s2, s3, root in good:
        for s0, s1 in product(range(r), repeat=2):
            old, od = a.apply((s0, s1, s2, s3), root)
            for replacement in range(r):
                new, nd = a.apply((replacement, s1, s2, s3), root)
                for k in range(5):
                    c = a.connectors[nd[k], od[k]]
                    counts[k][new[:k] + c + old[k:]] += 1
    denominator = r**5
    cap = F(H, d**4) * denominator
    assert cap.denominator == 1
    expected_total = len(good)*r**3
    for hist in counts:
        assert sum(hist.values()) == expected_total
        assert max(hist.values()) <= cap
    return dict(N=3, core_length=4, changed_coordinate=0,
                total_joint_instruction_tuples=denominator,
                accepted_tuples=expected_total, synchronizing_half_pairs=len(good),
                exact_point_probability_bound=str(F(H, d**4)),
                main_splice_max_probabilities=[str(F(max(h.values()), denominator)) for h in counts],
                main_splice_state_counts=[len(h) for h in counts])


def main():
    start = time.monotonic()
    result = dict(
        command='python3 -B experiments/20261215-120622-gap-frontier/roles/dense_alternatives/check.py',
        python=platform.python_version(), dependencies='standard library only',
        commit=subprocess.check_output(['git', 'rev-parse', 'HEAD'], text=True).strip(),
        composition='mul(p,q)[i]=p[q[i]]; rightmost first',
        target='global uniform transposition identity words; auxiliary product instructions',
        deterministic_cases=True, seeds=[1901, 2909, 3911],
        finite_words=finite_word_checks(),
        local_triple_certificates=local_triple_certificates(),
        coordinate_routes=random_coordinate_routes(),
        coordinate_density=exact_coordinate_density(),
    )
    result['elapsed_seconds'] = time.monotonic()-start
    result['script_sha256'] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    result['status'] = 'all assertions passed'
    (HERE/'results.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps({k: result[k] for k in ('status', 'elapsed_seconds', 'coordinate_density')}, indent=2))

if __name__ == '__main__':
    main()
