"""Exact finite checks of endpoint mass packing, moments and affine maps."""
from check_roots import Heat,emit
from math import comb,isqrt
from fractions import Fraction as F
from collections import Counter
from itertools import product, permutations, combinations

def ov(a,b):
    return sum(min(a[t],b[t]) for t in set(a)|set(b))


def pack(t):
    # Three-wire toy tape. At every attempt use a lazy bit, a
    # window bit and a five-bit rank modulo the product-cell size.
    h=Heat(3,5)
    x=(0,0,1,2,2)
    spaces=Counter({x:1})
    prob=Counter({x:F(1)})
    for _ in range(t):
        new=Counter()
        q=Counter()
        for u,w in spaces.items():
            new[u]+=64*w
            q[u]+=prob[u]/2
            for i in range(2):
                block=h.lookup[u,i]
                for rank in range(32):
                    new[block[rank%len(block)]]+=w
                for v in block:
                    q[v]+=prob[u]/(4*len(block))
        spaces,prob=new,q
        assert sum(q.values())==1
    assert sum(spaces.values())==2**(7*t)
    assert set(prob)==set(spaces)
    bitmass=Counter({v:F(count,2**(7*t)) for v,count in spaces.items()})
    delta=1-ov(bitmass,prob)
    assert delta<=F(t*max(len(v) for v in h.lookup.values()),32)
    y=(1,1,1,2,2)
    assert y in spaces
    raw=h.power({z:int(z==y) for z in h.words},t)
    target=Counter({z:F(a,h.den**t) for z,a in raw.items() if a})
    N=min(spaces.values())
    assigned=Counter({z:int(target[z]*N) for z in spaces})
    assert all(assigned[z]<=spaces[z] for z in spaces)
    assert sum(assigned.values())<=N
    unplaced=N-sum(assigned.values())
    assert F(unplaced,N)<=sum(a for z,a in target.items() if z not in spaces)+F(len(spaces),N)
    emit("tape fibers",steps=t,outcomes=len(spaces),min_size=N,uniform_error=delta,
         support_mass=sum(target[z] for z in spaces),covered=1-F(unplaced,N))


def affine():
    n=3
    points=range(2**n)
    sample=[0,1,2,3]
    outcomes={x:(x*x+2*x)%5 for x in points}
    base=Counter(outcomes.values())
    E=Counter()
    E2=Counter()
    tvsum=F(0)
    count=0
    dist=Counter()
    for a,b,c in permutations(range(1,8),3):
        if a^b^c==0:
            continue
        for offset in points:
            perm=[offset^((i&1)*a)^(((i>>1)&1)*b)^(((i>>2)&1)*c) for i in points]
            assert sorted(perm)==list(points)
            dist[perm[0],perm[1]]+=1
            q=Counter(outcomes[perm[i]] for i in sample)
            tvsum+=sum(abs(F(q[y],4)-F(base[y],8)) for y in base)/2
            for y in base:
                E[y]+=q[y]
                E2[y]+=q[y]**2
            count+=1
    assert len(dist)==56 and len(set(dist.values()))==1
    for y,k in base.items():
        p=F(k,8)
        m=F(E[y],count)
        assert m==4*p
        assert F(E2[y],count)-m*m==4*p*(1-p)*F(4,7)
    assert (tvsum/count)**2<=F(len(base),16)
    emit("affine rows",permutations=count,mean_tv=tvsum/count,distinct_pairs=len(dist))


def make(rows):
    for x in range(rows+1):
        for y in range(rows-x+1):
            yield [F(x,rows),F(y,rows),1-F(x+y,rows)]


def score():
    laws=list(make(3))
    tests=0
    for f in product((F(0),F(1,2),F(1)),repeat=3):
        m=[sum(x*y for x,y in zip(p,f)) for p in laws]
        raw=[sum(x*y*y for x,y in zip(p,f)) for p in laws]
        s=[x-y*y for x,y in zip(raw,m)]
        for i,j,k in product(range(len(laws)),repeat=3):
            mass=sum(map(min,laws[j],laws[k]))
            eps=max(abs(m[i]-m[j]),abs(raw[i]-raw[j]))
            assert (m[i]-m[k])**2*mass<=2*(s[i]+s[k]+3*eps)
            tests+=1
    emit("overlap moments",tests=tests)


def ball():
    h=Heat(3,5)
    x=(0,0,1,2,2)
    reach={x}
    for r in range(1,5):
        reach={v for u in reach for i in range(2) for v in h.lookup[u,i]}
        p=h.power({u:int(u in reach) for u in h.words},r)
        q=h.power({u:int(u==x) for u in h.words},4*r)
        w=h.power({u:int(u==x) for u in h.words},5*r)
        assert sum(p[u]*q[u] for u in h.words)==sum(w[u] for u in reach)
        emit("reverse and continue",radius=r,ball=len(reach),
             probability=F(sum(w[u] for u in reach),h.den**(5*r)))


def cycle():
    # A finite scale of the general-chain example, b=n^2 here.
    for n in (16,81,256):
        b=n*n
        rad=isqrt(isqrt(n**3))*n
        assert rad==round(n**.75)*n
        smallest=F(comb(2*b,b+n//4),4**b)
        assert smallest>=F(1,2*rad+1)
        emit("unrelated cycle",n=n,steps=b,radius=rad,central_count=2*(n//4)+1,
             lower=F(2*(n//4)+1,2*rad+1))


if __name__=="__main__":
    for t in (1,2,4,6):
        pack(t)
    affine()
    score()
    ball()
    cycle()
