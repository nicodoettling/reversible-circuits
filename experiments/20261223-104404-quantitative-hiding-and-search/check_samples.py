"""Exact small checks for the independent square record calculation."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import product
from math import comb
from check_prefix import emit
from check_rate import drift


def parity(z):
    return z.bit_count() & 1


def ratio(a):
    return Q(a, 6)


def expansion():
    # The unequal output alphabet tests zeros and a nonzero constant term.
    laws = [[ratio(a) for a in raw] for raw in ((3, 0, 3), (0, 2, 4))]
    ref = [(a+b)/2 for a, b in zip(*laws)]
    bias = [(a-b)/(a+b) for a, b in zip(*laws)]
    tau = sum(w*abs(v) for w, v in zip(ref, bias))
    zeta = sum(w*v*v for w, v in zip(ref, bias))
    assert tau*tau <= zeta and sum(w*v for w, v in zip(ref, bias)) == 0
    cases = moments = 0
    for m in range(1,5):
        d = 2**m
        for label in range(d):
            norms = [Q(0)]*(m+1)
            for rec in product(range(3), repeat=m):
                weight = real = Q(1)
                coeff = [Q(1)]
                for i, z in enumerate(rec):
                    bit = (label>>i)&1
                    weight *= ref[z]
                    real *= laws[bit][z]
                    coeff += [v*(-1)**bit*bias[z] for v in coeff]
                assert real == weight*sum(coeff)
                for j in range(m+1):
                    tail = sum(c for a,c in enumerate(coeff) if a.bit_count() >= j)
                    norms[j] += weight*tail**2
                cases += 1
            for j in range(m+1):
                assert norms[j] == sum(comb(m,h)*zeta**h for h in range(j,m+1))
                moments += 1
    emit("product and truncated second moments", records=cases, moments=moments,
         tv=str(tau), zeta=str(zeta))


def addresses():
    cases = 0
    for m,k in ((1,1),(3,2),(4,2),(3,3)):
        for t in range(1,m+1):
            h = (1<<t)-1
            for l in range(1<<m):
                dist = Counter()
                for a in product(range(1<<k),repeat=m):
                    u = 0
                    for i in range(m):
                        if ((l^h)>>i)&1:
                            u ^= a[i]
                    dist[u] += 1
                    sm = sum((-1)**sum(parity(s&v) for i,v in enumerate(a)
                                       if ((l^h)>>i)&1) for s in range(1<<k))
                    assert sm == (1<<k)*(u==0)
                    cases += 1
                assert len(dist)==(1 if l==h else 1<<k)
                assert len(set(dist.values())) == 1
    emit("uniform sums including the exceptional subset and zero secret", cases=cases)


def domination():
    cases = 0
    for a in product(range(3),repeat=9):
        n = sum(a)
        if not n:
            continue
        row = [sum(a[3*i:3*i+3]) for i in range(3)]
        col = [sum(a[i::3]) for i in range(3)]
        # Mass in integer units of 1/(2n) on a single rejection pass.
        accepted = [0]*3
        for j,c in enumerate(a):
            r,s = divmod(j,3)
            accepted[r] += c
            if r != s:
                accepted[s] += c
        assert sum(accepted) == 2*n-sum(a[::4])
        assert all(w>=max(x,y) for x,y,w in zip(row,col,accepted))
        cases += 1
    emit("common sampler with rejection", couplings=cases)


def heatbath():
    # True positive Toffolis on three wires, represented on all inputs.
    gate = [tuple(z ^ ((1<<t) if (z | (1<<t)) == 7 else 0)
                  for z in range(8)) for t in range(3)]
    def key(word):
        x = tuple(range(8))
        for a in reversed(word):
            x = tuple(gate[a][z] for z in x)
        return x
    classes = {}
    counts = backward = 0
    for size in (3,4):
        parts = defaultdict(list)
        for word in product(range(3),repeat=size):
            parts[key(word)].append(word)
        classes[size] = parts
        # Exact stationarity conditional on a prescribed hole position.
        for hole in (range(4) if size==3 else (None,)):
            mass = Counter()
            for word in product(range(3),repeat=size):
                bucket = parts[key(word)]
                for new in bucket:
                    z = new if hole is None else new[:hole]+(-1,)+new[hole:]
                    mass[z] += Q(1,len(bucket))
            assert len(mass)==3**size and set(mass.values()) == {1}
            counts += len(mass)
    for m in range(4,8):
        for j in range(m-1):
            i = min(j,m-4)
            assert i<=j and j+1<i+4
            for out in product(range(3),repeat=m-2):
                back = []
                for a in range(3):
                    word = out[:j]+(a,a)+out[j:]
                    back.append(classes[4][key(word[i:i+4])])
                assert back[0] == back[1] == back[2]
                backward += 1
    emit("iid preservation and common backward law", destinations=counts, exteriors=backward)


if __name__ == "__main__":
    expansion()
    addresses()
    domination()
    heatbath()
    drift()
