"""Small exact checks for hash occupancy, orientation and formula semantics."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from json import dumps
from math import log2, prod, sqrt


def emit(kind, **values):
    print(dumps(dict(test=kind, **values), sort_keys=True))


def gates():
    cases = 0
    for table in range(16):
        for repeated in range(2):
            # A local truth assignment (i,j,k) is excluded by one clause.
            clauses = [(i,j,k) for i,j,k in product(range(2),repeat=3)
                       if k != (table >> (2*i+j)) & 1]
            for a,b in product(range(2), repeat=2):
                if repeated and a != b:
                    continue
                good = [z for z in range(2)
                        if all(any(v != q for v,q in zip((a,b,z),clause))
                               for clause in clauses)]
                assert good == [(table >> (2*a+b)) & 1]
                cases += 1
    emit("gate extensions", cases=cases)


def hash_test(d):
    # Store all surviving sets as masks. One independent affine row per step.
    m = 1 << d
    j = 1 << d.bit_length()
    row = Counter()
    for a,b in product(range(m),range(2)):
        mask = sum(1 << x for x in range(m) if (a & x).bit_count()%2 == b)
        row[mask] += 1
    counts = Counter({(1 << m)-1: 1})
    errors = Counter()
    worst = F(0)
    for k in range(j):
        total = (2*m)**k
        assert sum(counts.values()) == total
        for feasible in range(1,1 << m):
            size = feasible.bit_count()
            first = sum(n*(feasible & z).bit_count() for z,n in counts.items())
            second = sum(n*(feasible & z).bit_count()**2 for z,n in counts.items())
            mean = F(size, 2**k)
            assert F(first,total) == mean
            assert F(second,total) - mean**2 == mean*(1-F(1,2**k))
            sat = F(sum(n for z,n in counts.items() if z & feasible),total)
            error = abs(sat - int(size >= 2**k))
            assert error <= min(mean,1/mean)
            errors[feasible] += error/j
            worst = max(worst,error)
        nxt = Counter()
        for z,n in counts.items():
            for h,p in row.items():
                nxt[h & z] += n*p
        counts = nxt
    assert max(errors.values()) <= F(3,j)
    emit("affine occupancy", tape_bits=d, thresholds=j, subsets=(1 << m)-1,
         worst_fixed=str(worst), worst_average=str(max(errors.values())))


def channel(name, outputs):
    # Two equal-length tables for the native conditionals, signs 0 and 1.
    m = len(outputs[0])
    assert len(outputs[1]) == m and m & (m-1) == 0
    d = m.bit_length()+1
    counts = Counter()
    for r,hold,coin,i in product(range(2),range(2),range(2),range(m)):
        counts[r,outputs[r if hold else coin][i]] += 1
    support = sorted(counts)
    p = {x:F(counts[x], 2 << d) for x in support}
    q = {(r,y):p[1-r,y] for r,y in support}
    assert sum(p.values()) == sum(q.values()) == 1
    assert all(F(1,3) <= p[x]/q[x] <= 3 for x in support)
    tv = sum(abs(p[x]-q[x]) for x in support)/2
    orig = [Counter(o) for o in outputs]
    excess = F(sum(abs(orig[0][y]-orig[1][y])
                   for y in set(orig[0]) | set(orig[1])),4*m)
    assert tv == excess
    mu = [sum(t[x]*log2(counts[x]) for x in support) for t in (p,q)]
    kl = sum(q[x]*log2(q[x]/p[x]) for x in support)
    assert abs(mu[0]-mu[1]-kl) < 1e-12
    assert kl+1e-12 >= 2*float(tv)**2*log2(2)
    for l in (1,2,3):
        j = 1 << (l*d).bit_length()
        for i,t in enumerate((p,q)):
            mean = square = 0.
            err = score = F(0)
            for xs in product(support,repeat=l):
                weight = prod(t[x] for x in xs)
                c = prod(counts[x] for x in xs)
                mean += weight*log2(c)
                square += weight*log2(c)**2
                good = c.bit_length()
                err += weight*F(abs(good-1-int(l*mu[i])),j)
                score += weight*F(good,j)
            assert abs(mean-l*mu[i]) < 1e-10
            assert square-mean**2 <= l*d*d/4+1e-10
            assert float(err) <= (d*sqrt(l)/2+1)/j
            assert abs(float(score)-l*mu[i]/j) <= 1/j+1e-10
            emit("smoothed channel, ideal threshold", name=name, l=l, j=j,
                 orientation=i, native_excess=str(excess), delta=round(kl,9),
                 threshold_loss=str(err), yes=str(score))


if __name__ == "__main__":
    gates()
    for d in (1,2,3):
        hash_test(d)
    channel("asymmetric",("aaab","accc"))
    channel("disjoint",("aa","bb"))
    channel("identical",("ab","ba"))
