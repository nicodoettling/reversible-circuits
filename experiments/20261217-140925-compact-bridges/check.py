"""Finite audits. No empirical claim of convergence."""
from collections import Counter, defaultdict
from fractions import Fraction
from hashlib import sha256
from itertools import combinations, permutations, product
import json
from math import prod
from pathlib import Path
import platform
from random import Random
import subprocess

import sampler as s

HERE = Path(__file__).resolve().parent
SEEDS = (71, 991, 1543)


def emit(case, **data):
    print(json.dumps(dict(case=case, **data), sort_keys=True), flush=True)


def nct(x, w):
    for t, *ctrl in reversed(w):
        if all(x & (1 << c) for c in ctrl):
            x ^= 1 << t
    return x


def cyclic(n, w, wire=False):
    for x in range(1 << n):
        y = x
        for h in reversed(w):
            if wire:
                y = ((2*y) % (1 << n)) + (y >> (n-1))
                y = y - y % 8 + h[y % 8]
            else:
                y = (y + 1) % (1 << n)
                if y < 4:
                    y = h[y]
        assert y == x


def cyclic_checks():
    for alt in (True, False):
        alphabet = [h for h in s.S4 if not alt or s.parity(h)]
        for N in (4, 6, 8, 10, 12, 16):
            # Literal multiplication, no overlap coordinates. Merge equal half products.
            e = tuple(range(N))
            g = {h: (h + e[4:])[1:] + (h[0],) for h in alphabet}
            half = {e: 1}
            for _ in range(N//2):
                new = Counter()
                for p, count in half.items():
                    for a in g.values():
                        new[tuple(a[i] for i in p)] += count
                half = new
            c = sum(v*half[s.inverse(p)] for p, v in half.items())
            expected = 2*3**N if alt else 6**N
            if N >= 10:
                assert c == expected
            emit('literal_count', N=N, alternating=alt, count=c,
                 predicted=expected, theorem_applies=N >= 10, half_products=len(half))
        fibers = defaultdict(set)
        for h, k in product(alphabet, repeat=2):
            fibers[s.compose(g[h], g[k])].add((h, k))
        for fiber in fibers.values():
            for h, k in fiber:
                assert set(s.pair_options(h, k, alt)) == fiber
        emit('pairs', N=N, alternating=alt, products=len(fibers),
             sizes=dict(Counter(map(len, fibers.values()))))
        for n in (4, 5, 6, 7, 8):
            if alt:
                lengths = []
                for h in alphabet:
                    code = s.lower(n, h)
                    assert all(len(set(gate)) == len(gate) and len(gate) <= 3
                               and min(gate) >= 0 and max(gate) < n for gate in code)
                    for x in range(1 << n):
                        z = (x + 1) % (1 << n)
                        assert nct(x, code) == (h[z] if z < 4 else z)
                    lengths.append(len(code))
                emit('NCT_compilation', n=n, sizes=lengths)
            for seed in SEEDS:
                rng = Random(seed)
                w = s.cyclic_sample(1 << n, rng, alt)
                assert all(h in alphabet for h in w)
                cyclic(n, w)
                for _ in range(100):
                    s.step(w, rng, alt)
                cyclic(n, w)
        emit('cyclic_samples', alternating=alt, widths=[4,5,6,7,8], updates=100, seeds=SEEDS)
    # Check every two-wire gauge and the direct and updated wire words.
    for a, b in product(s.S4, repeat=2):
        h = s.wire_gate(a, b)
        for x in range(8):
            y = h[x]
            assert a[y % 4] + (y & 4) == (x & 1) + 2*b[x >> 1]
    for n, seed in product((9, 10, 12), SEEDS):
        rng = Random(seed)
        w = s.wire_sample(n, rng)
        cyclic(n, w, True)
        for _ in range(100):
            s.wire_step(w, rng)
        cyclic(n, w, True)
    emit('wire_samples', gauges=24**2, widths=[9,10,12], updates=100, seeds=SEEDS)


def evaluate(N, word):
    p = list(range(N))
    for a, b in word:
        p[a], p[b] = p[b], p[a]
    return tuple(p)


def diagnostics(N, w):
    blocks = [{i} for i in range(N)]
    for a, b in w:
        merged = set.union(*(u for u in blocks if a in u or b in u))
        blocks = [u for u in blocks if u.isdisjoint(merged)] + [merged]
    profile = tuple(sorted((tuple(sorted(u)), sum(a in u for a, _ in w)) for u in blocks))
    def cycles(t):
        p = evaluate(N, t)
        unseen = set(range(N))
        lens = []
        while unseen:
            i = min(unseen)
            r = 0
            while i in unseen:
                unseen.remove(i)
                r += 1
                i = p[i]
            lens.append(r)
        return tuple(sorted(lens))
    return (profile, tuple(sorted(Counter(w).values())), sum(a == b for a,b in zip(w, w[1:])),
            tuple(cycles(w[:i]) for i in range(len(w)+1)),
            tuple(cycles(w[i:i+r]) for r in (2,3,4,5) for i in range(len(w)-r+1)))


def restricted_toffoli():
    for n in (4, 5, 6):
        gates = [(t,0,j) for t in (1,2) for j in range(1,n) if t != j]
        # Literal Cayley DP on truth tables, independent of coefficient histograms.
        e = bytes(range(1 << n))
        mats = [bytes(nct(x,[g]) for x in e) + bytes(range(1<<n,256)) for g in gates]
        counts = Counter({e:1})
        sizes = {}
        for m in range(1+(1<<n)):
            if m <= 10 or m == 1 << n:
                sizes[m] = counts[e]
                for seed in SEEDS:
                    try:
                        w, total = s.toffoli_sample(n,m,Random(seed))
                    except ValueError as exc:
                        assert not counts[e] and str(exc) == 'empty identity fiber'
                    else:
                        assert total == counts[e] and len(w) == m and all(g in gates for g in w)
                        assert all(nct(x,w)==x for x in e)
            nxt = Counter()
            for p, count in counts.items():
                for g in mats:
                    nxt[p.translate(g)] += count
            counts = nxt
        emit('two_target_toffoli', n=n, sizes=sizes, seeds=SEEDS)


def square_insertion():
    # Independent literal census for a full Toffoli and a full NCT fiber.
    for n, pure, m in ((3,True,8), (3,False,4), (4,True,4)):
        e = bytes(range(1 << n))
        gates = [(t,*c) for t in range(n) for k in ((2,) if pure else range(3))
                 for c in combinations([i for i in range(n) if i!=t], k)]
        tables = {g:bytes(nct(x,[g]) for x in e)+bytes(range(len(e),256)) for g in gates}

        def closed(k):
            for w in product(gates,repeat=k):
                p=e
                for g in reversed(w):
                    p=p.translate(tables[g])
                if p == e:
                    yield w

        prev, short = list(closed(m-2)), list(closed(m-4))
        counts = Counter(w[:i]+(g,g)+w[i:] for w in prev for i in range(0,m,2) for g in gates)
        independent = {w:sum(a==b for a,b in zip(w[::2], w[1::2]))
                       for w in closed(m)}
        assert counts == Counter(independent)
        h,D = m//2,len(gates)
        assert sum(counts.values()) == h*D*len(prev)
        assert sum(x*(x-1) for x in counts.values()) == h*(h-1)*D**2*len(short)
        tv = sum(abs(Fraction(x,counts.total()) - Fraction(1,len(independent)))
                 for x in independent.values())/2
        emit('square_insertion', n=n, pure=pure, m=m, D=D, counts=dict(Counter(independent.values())),
             preimages=counts.total(), tv=str(tv))


def projected():
    for N, k, total in ((3,4,27), (4,4,120), (4,6,3936)):
        src = s.transposition_source(N, k//2)
        assert src.total == total
        e = tuple(range(N))
        edges = tuple(combinations(e, 2))
        words = [w for w in product(edges, repeat=k) if evaluate(N,w) == e]
        assert len(words) == total
        diag = Counter(diagnostics(N, w) for w in words)
        assert all(set(Counter(w[i] for w in words).values()) == {total//len(edges)}
                   for i in range(k))
        # Compare exact corrected masses to independent enumeration of literal macro words.
        alphabet = set()
        for a,b in product(edges, repeat=2):
            p = evaluate(N,(a,b))
            alphabet.add(tuple((i,j) for i,j in enumerate(p) if i!=j))
        def good(w):
            for i in e:
                j = i
                for h in reversed(w):
                    j = dict(h).get(j,j)
                if i != j:
                    return False
            return True
        target = {w for w in product(alphabet, repeat=k//2) if good(w)}
        counts = Counter()
        weights = Counter()
        for w in words:
            out = tuple(s.pair_product(a,b) for a,b in zip(w[::2], w[1::2]))
            counts[out] += 1
            weights[out] += prod(Fraction(2, s.multiplicity(N,g)) for g in out)
        assert set(weights) == target and set(weights.values()) == {2**(k//2)}
        trials = []
        for seed in SEEDS:
            rng = Random(seed)
            for _ in range(10):
                out, t = s.corrected_pairs(N,src,rng)
                assert tuple(out) in target
                trials.append(t)
        emit('projection', N=N, source_length=k, source_count=total,
             diagnostic_classes=len(diag), profiles=len({x[0] for x in diag}),
             per_slot_per_edge=total//len(edges), raw_multiplicities=dict(Counter(counts.values())),
             target_count=len(target), mass_each=str(next(iter(weights.values()))),
             acceptance=str(sum(weights.values())/total), trials=trials, seeds=SEEDS)
    for N in (4, 8):
        src = s.transposition_source(N, N)
        trials = []
        for seed in SEEDS:
            out,t = s.corrected_pairs(N,src,Random(seed))
            assert len(out) == N
            for i in range(N):
                j=i
                for g in reversed(out):
                    j = dict(g).get(j,j)
                assert i == j
            trials.append(t)
        emit('projection_at_degree', N=N, seeds=SEEDS, trials=trials)


def detour():
    for d in (4, 8, 16, 32, 64):
        L = d*(d*d-1)
        J = (d+1)*(d*d+d+1)
        P = list(range(d)) + [0]
        Q = list(range(d+1)) + [0]
        z = d+1
        def cycle(path):
            return [(b,z,a) for a,b in zip(path,path[1:])]
        def matrix(path):
            return tuple(nct((1<<z) + (1<<i), cycle(path)) ^ (1<<z) for i in range(z))
        def mul(A,B):
            return tuple(xor(A[i] for i in range(z) if (b >> i)&1) for b in B)
        def xor(it):
            a = 0
            for x in it:
                a ^= x
            return a
        E = tuple(1<<i for i in range(z))
        def power(A,k):
            C = E
            while k:
                if k & 1:
                    C = mul(C,A)
                A = mul(A,A)
                k //= 2
            return C
        A,B = matrix(P),matrix(Q)
        assert power(A,d*d-1) == power(B,d*d+d+1) == E
        D = mul(power(A,d*d-2),B)
        assert power(D,4) == E and power(D,2) != E
        # All short windows, including every possible junction.
        paths = set()
        for left,right in product((P,Q),repeat=2):
            sequence = left[:-1]+right
            for i in range(len(sequence)-d+1):
                path = tuple(sequence[i:i+d])
                assert len(set(path)) == d
                paths.add(path)
        # One spare wire guarantees positive canonical spin.
        n = max(d+3, (L*(L+1)+3*J).bit_length())
        m = 1 << n
        y = (m//4) % (L//4)
        x,rem = divmod(m - 4*y*(L+1), L)
        assert rem == 0 and x >= 0
        # Verify the full word on its used wires for the first two sizes.
        if d <= 8:
            w = cycle(P)*((d*d-1)*x) + (cycle(P)*(d*d-2)+cycle(Q))*(4*y)
            assert len(w) == m
            # Linear at z=1, trivial at z=0. Check each whole-word column.
            for i in range(z):
                state = (1<<z)|(1<<i)
                assert nct(state, w) == state
        emit('detour', d=d,n=n,m=m,L=L,J=J,x=x,y=y,maximal_paths=len(paths),
             full_column_evaluation=d<=8)
    # Independent exhaustive NCT factorizations for the d=4 junction paths.
    n=6
    alphabet=[(t,*cc) for t in range(n) for j in range(3)
              for cc in combinations([i for i in range(n) if i!=t], j)]
    e=bytes(range(1<<n))
    def table(w):
        return bytes(nct(i,w) for i in e)+bytes(range(1<<n,256))
    gen = [table([g]) for g in alphabet]
    two = Counter(b.translate(a) for a,b in product(gen,repeat=2))
    words = set()
    for a,b in product((4,5),repeat=2):
        path=list(range(a))+list(range(b))+[0]
        for j in range(len(path)-3):
            words.add(tuple((path[i+1],5,path[i]) for i in range(j,j+3)))
    for word in words:
        t=table(word)
        assert sum(two[t.translate(g)] for g in gen)==1
    emit('junction_fibers', n=n, length=3, gates=len(gen), checked=len(words), count_each=1)


if __name__ == '__main__':
    assert __debug__
    src=HERE.parent/'20261216-224903-all-length'
    files=[HERE/'sampler.py',HERE/'check.py']+[src/(p+'.py') for p in
           ('compact','all_length','cycles','ranking','current')]
    emit('metadata', commit=subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip(),
         command=f'python3 -B experiments/{HERE.name}/check.py', python=platform.python_version(),
         dependency='stdlib',sha256={p.name:sha256(p.read_bytes()).hexdigest() for p in files})
    cyclic_checks()
    restricted_toffoli()
    square_insertion()
    projected()
    detour()
