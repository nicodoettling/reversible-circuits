"""Exact comparisons of all weight-two and weight-three candidate fibers."""
from itertools import product, permutations, combinations
from collections import defaultdict, Counter
from check_prefix import emit
from check_light import gates,subset


def support(w):
    for k in range(2,min(len(w),4)+1):
        for S in combinations(w,k):
            mask=0
            for c,t in S:
                mask|=c|t
            if mask.bit_count()<2*k:
                return False
    return True


def reconstruct(p,inputs):
    live=[x for x in inputs if x!=p[x]]
    out=[]
    for c in live:
        y=p[c]
        assert subset(c,y)
        d=[a for a in live if a!=c and subset(a,y)]
        if y.bit_count()==3:
            out.append((c,c^y))
        elif d:
            assert len(d)==1 and (d[0]&~c).bit_count()==1
            out.append((c,d[0]&~c))
        else:
            assert y.bit_count()==4
            out.extend((c,1<<i) for i in range(y.bit_length()) if (1<<i)&(y^c))
    return sorted(out)


def test(n,k,alpha=None):
    alphabet=gates(n) if alpha is None else alpha
    inputs=[x for x in range(1<<n) if x.bit_count()==2]
    selected=inputs+[x for x in range(1<<n) if x.bit_count()==3]
    table={(c,t):bytes(a^t if subset(c,a) else a for a in range(1<<n))
           for c,t in alphabet}
    def image(w):
        p=bytes(range(1<<n))
        for g in w:
            p=bytes(map(table[g].__getitem__,p))
        return p
    def key(p):
        return bytes(map(p.__getitem__,inputs))
    forces={}
    counts=Counter()
    for w in product(alphabet,repeat=k):
        if not support(w):
            continue
        p=image(w)
        z=key(p)
        if z not in forces:
            forces[z]=reconstruct(p,inputs)
        assert sorted(w)==forces[z]
        counts['success']+=1
        counts['double']+=len({c for c,t in w})<k
        counts['chain']+=any(p[x].bit_count()==4 for x in inputs)
    fibers=defaultdict(list)
    for w in product(alphabet,repeat=k):
        p=image(w)
        z=key(p)
        if z in forces:
            assert sorted(w)==forces[z]
            fibers[bytes(map(p.__getitem__,selected))].append(w)
            counts['checked']+=1
    for v in fibers.values():
        w=v[0]
        p=image(w)
        constraints=[]
        for i,(c,t) in enumerate(w):
            for j,(d,u) in enumerate(w):
                if i==j or not t&d:
                    continue
                x=c|(d^t)
                S=c|t|d|u
                y=p[x]&S
                assert y in (x^t,x^t^u)
                constraints.append((w[i],w[j]) if y==x^t^u else (w[j],w[i]))
        expected={t for t in permutations(w)
                  if all(t.index(a)<t.index(b) for a,b in constraints)}
        assert set(v)==expected
        assert all(image(t)==p for t in v)
    assert counts["success"]==counts["checked"]
    emit("support rule and arbitrary rivals on same alphabet",n=n,k=k,
         native=alpha is None,alphabet=len(alphabet),words=len(alphabet)**k,
         fibers=len(fibers),**counts)


if __name__=="__main__":
    for n,k in [(3,0),(3,1),(3,2),(4,2),(4,3),(5,2),(5,3),(6,3),(7,2)]:
        test(n,k)
    def g(a,b,c):
        return ((1<<a)|(1<<b),1<<c)
    test(8,4,[g(*tr) for tr in [(0,1,2),(0,1,3),(0,2,3),(1,3,2),
         (3,4,5),(2,5,4),(1,4,5),(1,5,3),(4,5,2),(5,6,7),(4,6,7),
         (2,6,7),(0,6,7),(1,6,7)]])
