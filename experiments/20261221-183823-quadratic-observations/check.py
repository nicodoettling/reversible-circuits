"""Exhaustive correctness controls for the local observation reduction."""
from collections import Counter
from fractions import Fraction
from itertools import product
from json import dumps


def emit(kind, **data):
    print(dumps(dict(test=kind, **data), sort_keys=True))


def bits(k):
    return product(range(2), repeat=k)


def check_table(repeated):
    # One bit per key. A fixed expansion need only have the correct length.
    def pad(key, port, opposite):
        return ((key * 0x9E37 + 0x46CF) >> (4 * port + 2 * opposite)) & 3

    cases = 0
    for table in range(16):
        def gate(a, b):
            return (table >> (2*a+b)) & 1
        for assignment in bits(1 if repeated else 2):
            x, y = assignment[0], assignment[-1]
            for state in bits(7 if repeated else 10):
                pu, pv, pw = state[0], state[0 if repeated else 1], state[-1]
                ku = state[1:3] if repeated else state[2:4]
                kv = ku if repeated else state[4:6]
                kw = state[-3:-1]
                a, b = pu ^ x, pv ^ y
                rows, used = {}, set()
                for i, j in bits(2):
                    color = pw ^ gate(i ^ pu, j ^ pv)
                    label = 2*color + kw[color]
                    rows[i,j] = label ^ pad(ku[i],0,j) ^ pad(kv[j],1,i)
                    missing = [(0,i,0,j)] if i != a else []
                    if j != b:
                        missing.append((0 if repeated else 1,j,1,i))
                    assert bool(missing) == ((i,j) != (a,b))
                    assert not (set(missing) & used)
                    used.update(missing)
                assert len(used) == 4
                recovered = rows[a,b] ^ pad(ku[a],0,b) ^ pad(kv[b],1,a)
                assert (recovered >> 1) ^ pw == gate(x,y)
                assert recovered & 1 == kw[recovered >> 1]
                cases += 1
    emit("label decoding and unused block indices", repeated=repeated, cases=cases)


def parity_paths():
    # A parity path sum of parallel monomials for a selected key.
    # c = m + (a+x)(b+y), selected key = k0 + c(k0+k1).
    count = 0
    for a,b,x,y,m,k0,k1 in bits(7):
        branches = [(k0,)]
        for term in [(m,), (a,b), (a,y), (x,b), (x,y)]:
            branches.extend([term+(k0,), term+(k1,)])
        paths = sum(all(labels) for labels in branches)
        c = m ^ ((a ^ x) & (b ^ y))
        assert paths % 2 == (k0,k1)[c]
        count += 1
    emit("parity paths for selected row key", cases=count)


def check_masks(k):
    for monomials in bits(k):
        counts = Counter()
        for tape in bits(2*k-1):
            t = (0,) + tape[k:] + (0,)
            v = tuple(a ^ b for a,b in zip(monomials,tape))
            z = tuple(tape[j] ^ t[j] ^ t[j+1] for j in range(k))
            counts[v+z] += 1
        assert all(counts[u] == int((sum(u)-sum(monomials)) % 2 == 0)
                   for u in bits(2*k))
    emit("uniform parity classes", k=k, cases=2**(3*k-1))


def check_lift():
    # Upper-triangular slots 00 01 02 11 12 22. Two public bits.
    def linear(m):
        return m[1] ^ m[5], m[0] ^ m[3] ^ m[5]
    kernel = [r for r in bits(6) if linear(r) == (0,0)]
    source, public, planted, simulated = (Counter() for _ in range(4))
    for u in bits(3):
        y = (u[0]*u[1] ^ u[2], u[0] ^ u[1] ^ u[2])
        source[y,u[0]] += Fraction(1,8)
        public[y] += Fraction(1,8)
        uu = tuple(u[i]*u[j] for i in range(3) for j in range(i,3))
        assert linear(uu) == y
        for r in kernel:
            z = tuple(x ^ b for x,b in zip(uu,r))
            planted[z,u[0]] += Fraction(1,8*len(kernel))
        for z in bits(6):
            if linear(z) == y:
                simulated[z,u[0]] += Fraction(1,8*len(kernel))
    assert planted == simulated and sum(planted.values()) == 1
    for y in public:
        assert sum(source[y,b]/public[y] for b in range(2)) == 1
    gap = max(abs(sum(src*(f[2*(2*y[0]+y[1])+b]-f[2*(2*y[0]+y[1])+1-b])
                      for (y,b),src in source.items())) for f in bits(8))
    excess = max(sum(source[y,f[2*y[0]+y[1]]] for y in public)
                 for f in bits(4)) - Fraction(1,2)
    assert gap == 2*excess and 0 < gap < 1
    emit("linear lift and public shift", kernel=len(kernel), tests=256,
         assignments=8, predictors=16, excess=str(excess), gap=str(gap))


if __name__ == "__main__":
    for flag in (False,True):
        check_table(flag)
    parity_paths()
    for k in range(1,6):
        check_masks(k)
    check_lift()
