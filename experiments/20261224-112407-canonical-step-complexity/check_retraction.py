"""Exact small cases for a common deterministic representation."""
from collections import Counter, defaultdict
from functools import lru_cache
from fractions import Fraction as Q
import itertools as it
import json
import math


def log(**fields):
    print(json.dumps(fields, sort_keys=True))


def trace_one(b):
    return 1 << (b-1)


@lru_cache(maxsize=None)
def mul(x,y,b):
    if b == 1:
        return x & y
    k = b//2
    hi,lo = divmod(x,1<<k)
    hj,lj = divmod(y,1<<k)
    mix = mul(hi,hj,k)
    return ((mul(hi,lj,k)^mul(lo,hj,k)^mix)<<k) ^ mul(lo,lj,k) ^ mul(mix,trace_one(k),k)


def trace(x,b):
    result = 0
    for _ in range(b):
        result ^= x
        x = mul(x,x,b)
    return result


def fields():
    for b in (1,2,4,8):
        size = 1<<b
        assert trace(trace_one(b),b) == 1
        assert {trace(x,b) for x in range(size)} == {0,1}
        for x in range(1,size):
            assert len({mul(x,y,b) for y in range(size)}) == size
        log(case="field",b=b,size=size,trace_one=trace_one(b))


def masks(ell,b):
    out = Counter()
    size = 1<<b
    for x,y in it.product(range(size),repeat=2):
        u = x
        m = 0
        for i in range(ell):
            m |= (u&1)<<i
            u = mul(u,y,b)
        out[m] += 1
    bias = max(abs(sum(((-1)**((j&v).bit_count()))*cnt for v,cnt in out.items()))
               for j in range(1,1<<ell))
    assert bias <= (ell-1)*size
    log(case="mask",ell=ell,b=b,largest_bias=str(Q(bias,size**2)))
    return {v:Q(c,size**2) for v,c in out.items()}


def reflections():
    cases = 0
    for n in range(1,10):
        for recs in it.product((0,1), repeat=n):
            f = lambda i,j: ((j-i)%n if recs[i]==recs[(j-i)%n] else i)
            for i,j in it.product(range(n),repeat=2):
                assert f(f(i,j),j)==i
                cases += 1
            for i in range(n):
                by_reflection = sorted(f(i,j) for j in range(n))
                by_reject = sorted(j if recs[j]==recs[i] else i for j in range(n))
                assert by_reflection==by_reject
    log(case="reflections",inputs=cases)


def squaring():
    ell,b,n = 3,4,4
    d = masks(ell,b)
    labels = list(range(1<<ell))
    family = list(it.permutations(range(n)))
    for trial in range(5):
        left = [family[(5*s+trial)%24] for s in labels]
        right = [family[-1-(s*7+trial)%24] for s in labels]
        # Uniform and correlated choices for two different operator families.
        errors = []
        for g in it.product((0,1),repeat=n):
            result = [Q(0)]*n
            for s,i in it.product(labels,range(n)):
                actual = sum(p*g[right[s^v][left[s][i]]] for v,p in d.items())
                ideal = Q(sum(g[h[left[s][i]]] for h in right),len(labels))
                result[i] += (actual-ideal)/len(labels)
            assert sum(x*x for x in result) <= Q(ell-1,2**b)**2*sum(g)
            errors.append(sum(abs(x) for x in result)/n)
        log(case="two-programs",trial=trial,max_mean=str(max(errors)),
            state_count=n,indicator_tests=len(errors))


def act(word,z):
    for i,j,k in reversed(word):
        z ^= ((z>>i)&(z>>j)&1)<<k
    return z


def record(word):
    return tuple(tuple(g for g in word if i in g) for i in range(6))


def greedy(rec,take):
    left = [list(x) for x in rec]
    w = []
    while any(left):
        g = take(x[0] for x in left if x and all(left[i][0]==x[0] for i in x[0]))
        w.append(g)
        for i in g:
            left[i].pop(0)
    return tuple(w)


def reps():
    abc = [(0,1,2),(3,4,5),(0,1,4),(1,3,2)]
    for m in (1,2,4,6):
        group = defaultdict(list)
        for w in it.product(abc,repeat=m):
            group[record(w)].append(w)
        overridden = 0
        total = 0
        for a,items in group.items():
            lo,hi = greedy(a,min),greedy(a,max)
            assert lo==min(items) and hi==max(items)
            for bit in (0,1):
                def rep(w):
                    if w==lo or w==hi:
                        return w
                    return (lo,hi)[bit]
                for w in items:
                    v=rep(w)
                    assert rep(v)==v and record(v)==a
                    if v!=(lo,hi)[bit]:
                        overridden += 1
                    assert all(act(w,z)==act(v,z) for z in range(64))
                    total += 1
        log(case="fixed-points",slots=m,classes=len(group),checks=total,
            overridden=overridden)


def ranks():
    for n in (4,5,6,7,8):
        fact = math.factorial(n)
        indexes = Counter((j*64)//fact for j in range(fact))
        tv = sum(abs(Q(indexes[k],fact)-Q(1,64)) for k in range(64))/2
        assert tv<=Q(64,fact)
        log(case="rank",n=n,leaves=64,variation=str(tv))


if __name__=="__main__":
    fields()
    masks(5,4)
    masks(8,8)
    reflections()
    squaring()
    reps()
    ranks()
def weighted():
    # Five free positions, two overlapping four-slot heat baths.
    words = list(it.permutations(range(5)))
    flip = lambda u: tuple(1-i if i<=1 else i for i in u)
    first = {u for u in words if u.index(0)<u.index(2)<u.index(1)
             and u.index(3)<u.index(4)}
    second = {flip(u) for u in first}
    assert not (first & second)
    def step(v):
        left = Counter()
        right = Counter()
        for u,w in v.items():
            left[u[0]] += w
            right[u[-1]] += w
        return {u:48*v[u]+left[u[0]]+right[u[-1]] for u in words}
    def start(zone):
        return {u:int(u in zone) for u in words}
    v0,v1 = start(first),start(second)
    for s in range(1,10):
        v0,v1 = step(v0),step(v1)
        w0 = sum(v1[u] for u in first)
        w1 = sum(v0[u] for u in second)
        assert w0 == w1 and w1 > 0
        diff = {u: (v1[u] if u in first else 0)-(v0[u] if u in second else 0)
                for u in words}
        assert all(diff[u] == -diff[flip(u)] for u in words)
        proj = sum((u.index(1)-u.index(0))*diff[u] for u in words)
        assert proj >= 2*w0
        distinct = len({v1[u] for u in first})
        assert distinct > 1
        z = diff
        for _ in range(8):
            z = step(z)
        assert all(z[u] >= 0 for u in first)
        log(case="edge-weights", s=s, weights=distinct, points=len(first),
            relative_gap_projection=str(Q(proj,w0)))


if __name__=="__main__":
    weighted()
def sparse_selection():
    # The rank interval is partitioned into unequal subintervals.
    masses = (Q(1,2),Q(1,3),Q(1,8),Q(1,24))
    assert sum(masses)==1
    for n in (4,5,6,7,8,9,10,26,50,100):
        fact=math.factorial(n)
        d=(n-1).bit_length()**2
        p=Q(1,2**d)
        nums=[]
        q=Q()
        for q0 in masses:
            cnt=math.ceil((q+q0)*p*fact)-math.ceil(q*p*fact)
            assert abs(Q(cnt,fact)-p*q0) <= Q(1,fact)
            nums.append(cnt)
            q+=q0
        assert Q(sum(nums),fact)<=p+Q(1,fact)
        if n<=8:
            check=[0]*4
            for i in range(fact):
                q=Q()
                for j,q0 in enumerate(masses):
                    q+=q0
                    if Q(i,fact)<q*p:
                        check[j]+=1
                        break
            assert check==nums
        log(case="sparse",n=n,exponent=d,selected=sum(nums))


if __name__=="__main__":
    sparse_selection()
