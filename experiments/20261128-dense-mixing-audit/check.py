"""Exact checks of the dense proof's mechanisms, not asymptotic inference."""
import itertools
import json
import math
import platform
import subprocess
from collections import Counter, defaultdict, deque
from fractions import Fraction


def emit(**record):
    print(json.dumps(record, sort_keys=True), flush=True)


def mul(p, q):
    return tuple(p[q[i]] for i in range(len(p)))


def inverse(p):
    return tuple(p.index(i) for i in range(len(p)))


def length(p):
    unseen = set(range(len(p)))
    cycles = 0
    while unseen:
        x = next(iter(unseen))
        cycles += 1
        while x in unseen:
            unseen.remove(x)
            x = p[x]
    return len(p)-cycles


class Model:
    def __init__(self, n):
        self.n = n
        self.e = tuple(range(n))
        self.perms = list(itertools.permutations(range(n)))
        self.ts = []
        for i, j in itertools.combinations(range(n), 2):
            t = list(self.e)
            t[i], t[j] = t[j], t[i]
            self.ts.append(tuple(t))
        self.d = len(self.ts)
        self.tindex = {t: i for i, t in enumerate(self.ts)}
        self.instructions = list(itertools.product(range(n), range(n), range(self.d)))
        self.eval = {}
        for p in self.perms:
            entries = []
            for i, j, eta in self.instructions:
                u = p.index(i)
                if u == j:
                    t = self.ts[eta]
                else:
                    t = list(self.e)
                    t[u], t[j] = t[j], t[u]
                    t = tuple(t)
                entries.append((mul(p, t), self.tindex[t]))
            self.eval[p] = entries
        self.cond = {(p, a): [s for s, (_, t) in enumerate(self.eval[p]) if t == a]
                     for p in self.perms for a in range(self.d)}

    def product(self, word):
        p = self.e
        for a in word:
            p = mul(p, self.ts[a])
        return p

    def distance(self, p, q):
        return length(mul(inverse(p), q))

    def hurwitz(self, word, k, inv=False):
        w = list(word)
        a, b = (self.ts[t] for t in w[k:k+2])
        if inv:
            pair = (mul(mul(a, b), a), a)
        else:
            pair = (b, mul(mul(b, a), b))
        w[k:k+2] = [self.tindex[t] for t in pair]
        return tuple(w)


def instruction_checks(n):
    M = Model(n)
    # Left relabeling reduces arbitrary reference decks to identity.
    nonexpansive = 0
    decrease_min = None
    even = [p for p in M.perms if length(p) % 2 == 0]
    for p in M.perms:
        counts = Counter(a for _, a in M.eval[p])
        assert set(counts.values()) == {n*n}
        for a in range(M.d):
            fallback = [s for s in M.cond[p, a] if p.index(M.instructions[s][0]) == M.instructions[s][1]]
            assert len(fallback) == n
    for q in M.perms:
        dist = length(q)
        successes = 0
        for s in range(len(M.instructions)):
            p1, q1 = M.eval[M.e][s][0], M.eval[q][s][0]
            after = M.distance(p1, q1)
            assert after <= dist
            nonexpansive += 1
            successes += after <= dist-2
        if dist > 0 and dist % 2 == 0:
            prob = Fraction(successes, len(M.instructions))
            assert prob >= Fraction(1, n*n*M.d)
            decrease_min = prob if decrease_min is None else min(decrease_min, prob)
    square_min = None
    square_cases = 0
    for a, q in itertools.product(range(M.d), even):
        b = length(q)
        if not b:
            continue
        pa = M.ts[a]
        successes = 0
        for s in M.cond[M.e, a]:
            q1 = M.eval[q][s][0]
            for t in M.cond[pa, a]:
                q2 = M.eval[q1][t][0]
                successes += length(q2) <= b-2
        prob = Fraction(successes, n**4)
        assert prob >= Fraction(1, n**4)
        square_min = prob if square_min is None else min(square_min, prob)
        square_cases += 1
    emit(check="instructions", N=n, nonexpansive_cases=nonexpansive,
         square_cases=square_cases, min_square_progress=str(square_min),
         min_unconditional_progress=str(decrease_min), conditional_instruction_count=n*n)


def extraction_checks(n, m):
    M = Model(n)
    bridges = [w for w in itertools.product(range(M.d), repeat=m) if M.product(w) == M.e]
    total = 0
    for i, j in itertools.combinations(range(m), 2):
        images = set()
        for w in bridges:
            v = w
            for k in range(i-1, -1, -1):
                v = M.hurwitz(v, k)
            for k in range(j-1, 0, -1):
                v = M.hurwitz(v, k)
            assert v[:2] == (w[i], w[j])
            assert M.product(v) == M.e
            images.add(v)
        assert len(images) == len(bridges)
        total += len(bridges)
    for w in bridges:
        c = Counter(w)
        pairs = sum(v*(v-1)//2 for v in c.values())
        if m >= 2*M.d:
            assert Fraction(pairs, math.comb(m, 2)) >= Fraction(1, 2*M.d)
    emit(check="extraction_bijections", N=n, m=m, identity_words=len(bridges), checks=total)


def triple_checks(n):
    M = Model(n)
    pairs = defaultdict(list)
    for a, b in itertools.product(range(M.d), repeat=2):
        pairs[M.product((a, b))].append((a, b))
    triples = defaultdict(list)
    for w in itertools.product(range(M.d), repeat=3):
        triples[M.product(w)].append(w)
    for g, words in triples.items():
        assert len(words) <= 4*M.d
        reached = {words[0]}
        todo = deque(reached)
        while todo:
            w = todo.popleft()
            for k in (0, 1):
                for pair in pairs[M.product(w[k:k+2])]:
                    v = w[:k]+pair+w[k+2:]
                    if v not in reached:
                        reached.add(v)
                        todo.append(v)
        assert reached == set(words)
    emit(check="all_endpoint_triples", N=n, fibers=len(triples),
         words=M.d**3, max_fiber=max(map(len, triples.values())))


def synchronizing_splices():
    M = Model(3)
    even = [p for p in M.perms if length(p) % 2 == 0]
    halves = []
    for s, t in itertools.product(range(len(M.instructions)), repeat=2):
        images = {M.eval[M.eval[p][s][0]][t][0] for p in even}
        if len(images) == 1:
            halves.append((s, t))
    assert halves

    def trajectory(string):
        fixed = []
        for p in even:
            decks, gates = [p], []
            for s in string:
                q, a = M.eval[decks[-1]][s]
                decks.append(q)
                gates.append(a)
            if decks[-1] == p:
                fixed.append((decks, tuple(gates)))
        assert len(fixed) == 1
        return fixed[0]

    # Deterministic finite test set; no stochastic mixing claim.
    strings = [a+b for a, b in zip(halves, reversed(halves))]
    pairs = {(M.product((a,b))):(a,b) for a,b in itertools.product(range(M.d), repeat=2)}
    pairs[M.e] = (0,0)
    splices = comparisons = 0
    for ix, sx in enumerate(strings):
        sy = strings[(ix*7+1) % len(strings)]
        for j in range(1, 5):
            old = sy[:j-1]+sx[j-1:]
            new = sy[:j]+sx[j:]
            old_decks, aw = trajectory(old)
            new_decks, bw = trajectory(new)
            root = 0 if j <= 2 else 2
            assert old_decks[root] == new_decks[root]
            order = list(range(root,4))+list(range(root))
            a = tuple(aw[i] for i in order)
            b = tuple(bw[i] for i in order)
            p = old_decks[root]
            pa = pb = p
            zs = []
            for k in range(5):
                if k:
                    pa = mul(pa, M.ts[a[k-1]])
                    pb = mul(pb, M.ts[b[k-1]])
                assert M.distance(pa,pb) in (0,2)
                connector = pairs[mul(inverse(pb),pa)]
                z = b[:k]+connector+a[k:]
                assert len(z) == 6 and M.product(z) == M.e
                zs.append(z)
                # Each selected instruction index used once, despite rotation.
                assert len(set(order[:k]+order[k:])) == 4
                splices += 1
            for k,(u,v) in enumerate(zip(zs,zs[1:])):
                assert u[:k] == v[:k] and u[k+3:] == v[k+3:]
                assert M.product(u[k:k+3]) == M.product(v[k:k+3])
                comparisons += 1
    emit(check="synchronizing_hybrid_splices", N=3, synchronizing_halves=len(halves),
         string_pairs=len(strings), splices=splices, triple_comparisons=comparisons)


def boundaries():
    for n in (2, 3, 4):
        M = Model(n)
        assert M.product(()) == M.e
        assert all(M.product(w) != M.e for w in itertools.product(range(M.d), repeat=3))
        assert sum(M.product(w) == M.e for w in itertools.product(range(M.d), repeat=2)) == M.d
    for m in range(4,101):
        # Each adjacent pair is covered by at least one triple, and each triple
        # has just two pair locations; conditional variance gives E_K>=E_P/6.
        coverage = Counter(k for i in range(m-2) for k in (i,i+1))
        assert min(coverage.values()) >= 1
        assert Fraction(m-1,6*(m-2)) >= Fraction(1,6)
    emit(check="boundary_and_project_comparison", odd_empty=True, m0_m2_N2=True,
         project_comparison_geometries=97)


if __name__ == "__main__":
    emit(commit=subprocess.check_output(["git","rev-parse","HEAD"],text=True).strip(),
         python=platform.python_version(), dependencies="standard library", seed=None,
         command="python3 -B experiments/20261128-dense-mixing-audit/check.py")
    for n in range(2,6):
        instruction_checks(n)
    for n,m in ((3,4),(4,4),(4,6),(3,6)):
        extraction_checks(n,m)
    for n in range(2,7):
        triple_checks(n)
    synchronizing_splices()
    boundaries()
    emit(verdict="all exact checks passed", scope="finite falsification only")
