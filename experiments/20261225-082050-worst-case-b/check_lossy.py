"""Exact small examples for the direct comparison. There is no security test."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product, permutations

from check_endpoint import report


def dot(x,y):
    return (x & y).bit_count() & 1


def affine(r,s,x):
    return (dot(x,r) ^ (r>>s)) & 1


def all_maps():
    # Masks have pairwise independent signs conditional on arbitrary tree bits.
    # Three vector values, one of them fixed by simultaneous exchange.
    rows = (0,1,2)
    flip = (1,0,2)
    cases = doubles = 0
    for A in product(range(2),repeat=4):
        for tree in product(range(2), repeat=4):
            scores = []
            for key in range(8):
                signs = [tree[x]^affine(key,2,x) for x in range(4)]
                imbalance = sum(abs(sum((-1)**signs[i] for i,z in enumerate(A)
                                        if z == w)) for w in set(A))
                scores.append(imbalance)
                for F in product(rows,repeat=2):
                    raw = [flip[F[z]] if signs[x] else F[z] for x,z in enumerate(A)]
                    switched = [flip[z] for z in raw]
                    assert len({min(z,flip[z]) for z in raw}) <= len(set(A))
                    gap = sum(abs(raw.count(z)-switched.count(z)) for z in rows)//2
                    assert gap <= imbalance
                    doubles += len(set(raw)) > len(set(A))
                    cases += 1
            assert Q(sum(scores),8)**2 <= len(set(A))*4
    assert doubles
    report("small image and independent signs", cases=cases, raw_bound_failures=doubles)


def reindex():
    # Fully independent small leaves. Reindexing is a bijection of sign tables.
    # For a low-image map it need not be a bijection.
    count = 0
    failures = 0
    for A in product(range(4),repeat=4):
        val = Counter(tuple(g[a] for a in A)
                      for g in product(range(2),repeat=4))
        if len(set(A)) == 4:
            assert len(val)==16 and set(val.values())=={1}
            count+=1
        else:
            assert len(val)<16
            failures+=1
    report("reindex", injective=count, smaller=failures)


def signs():
    # At most 2 occupied fibers. Uniform evaluation over F at each address.
    # Force non-symmetric rows, then exchange as a whole per image point.
    D = [0,0,1,2]
    flip = (1,0,2)
    tv = Q(sum(abs(D.count(y)-D.count(flip[y])) for y in range(3)),2*len(D))
    checks = strict = 0
    for A in product(range(2),repeat=4):
        for g in product(range(2),repeat=2):
            def law(j):
                return Counter(tuple(flip[F[z]] if z<j and g[z] else F[z]
                                     for z in A) for F in product(D,repeat=2))
            def variation(p,q):
                return Q(sum(abs(p[x]-q[x]) for x in p.keys()|q.keys()),2*len(D)**2)
            v = [law(j) for j in range(3)]
            diffs = [variation(v[j],v[j+1]) for j in range(2)]
            assert all(diffs[j] == tv*(g[j] and j in A) for j in range(2))
            gap = variation(v[0],v[2])
            assert gap<=sum(diffs)<=tv*len(set(A))
            strict += gap<tv*len(set(A))
            checks+=1
    report("one switch per attained image", cases=checks, strict=strict, row_tv=str(tv))


def decision():
    grid=[Q(j,16) for j in range(17)]
    checks=0
    for u,v,w in product(grid,repeat=3):
        value=u-v+w
        p=(u+(1-v)+w+Q(1,2))/4
        assert p==Q(1,2)+(value-Q(1,2))/4
        if u>=Q(3,4) and abs(v-w)<=Q(1,8):
            assert p>=Q(1,2)+Q(1,32)
        if w<=Q(1,4) and abs(u-v)<=Q(1,8):
            assert p<=Q(1,2)-Q(1,32)
        checks+=1
    report("three releases, one call", cases=checks)


def transcript():
    # One-bit target. Fiber-uniform simulation. Empty fibers use a default.
    tests=0
    for A in permutations(range(5),4):
        real,sim=Counter(),Counter()
        for H in range(8):
            for x in range(4):
                sim[H,dot(H,A[x]),x]+=Q(1,32)
            for z in (0,1):
                X=[x for x in range(4) if dot(H,A[x])==z] or [0]
                for x in X:
                    real[H,z,x]+=Q(1,16*len(X))
        gap=sum(abs(real[w]-sim[w]) for w in real.keys()|sim.keys())/2
        assert gap**2<=Q(1,8)
        assert sum(real.values())==sum(sim.values())==1
        tests+=1
    report("statistical transcript", cases=tests)


if __name__=="__main__":
    all_maps()
    reindex()
    signs()
    decision()
    transcript()
