"""Deterministic audits of placement, locality, and the adjoint order at the endpoint."""
from check import emit,action
from collections import Counter,defaultdict
from itertools import product,combinations
from math import comb,lcm,prod
from fractions import Fraction as Q

def arrange(s,slots,background):
    t=list(background)
    for i,c in zip(slots,s):t.insert(i,c)
    return tuple(t)

def move_left(x,p):
    return x[:p-1]+x[p:p+2]+x[p-1:p]+x[p+2:]
def move_right(x,p):
    return x[:p]+x[p+2:p+3]+x[p:p+2]+x[p+3:]

def placements(h):
    # Background symbols are distinct. A small external corridor follows the interval.
    inner=tuple(range(h-5))
    outer=tuple(range(h, h+6))
    counts=Counter()
    for word,wide,beg in [('ARBCR','ARBRRCR',3),('RBCRA','RBRRCRA',2)]:
        roots=Counter()
        dst=Counter()
        bottleneck=Counter()
        for P in combinations(range(h+2),7):
            a,c=P[beg:beg+2]
            U=P[:beg]+tuple(p-2 for p in P[beg+2:])
            full=arrange(wide,P,inner)
            old=arrange(word,U,inner)
            roots[U]+=1
            counts['augmented']+=1
            # Verify insertion and inverse transport for all original reserve indices.
            for off in (0,2,4,6):
                m=h+off
                x=old+outer[:off]+('q','q')+outer[off:]
                at=x
                for loc in range(m,a,-1):
                    assert at[loc:loc+2]==('q','q')
                    new=move_left(at,loc)
                    assert move_right(new,loc-1)==at
                    # With known original index, remove the pair at its current position.
                    now=new[:loc-1]+new[loc+1:]
                    assert now[:m]+('q','q')+now[m:]==x
                    at=new
                    counts['slides']+=1
                assert at==old[:a]+('q','q')+old[a:]+outer
                at=at[:a]+('R','R')+at[a+2:]
                for loc in range(a+1,c):
                    assert at[loc]=='R' and isinstance(at[loc+1],int)
                    if off==0:
                        bottleneck[at,loc]+=1
                        dst[at,loc,c]+=1
                    at=at[:loc]+(at[loc+1],at[loc])+at[loc+2:]
                    counts['separations']+=1
                assert at==full+outer
                counts['exterior_checks']+=1
        assert sum(roots.values())==comb(h+2,7)
        assert len(roots)==comb(h,5)
        assert max(roots.values())<=comb(h+2,2)
        assert max(dst.values(),default=1)==1
        assert max(bottleneck.values(),default=0)<=h
        counts['peak_without_destination']=max(counts['peak_without_destination'],max(bottleneck.values(),default=0))
        counts['peak_initial_weight']=max(counts['peak_initial_weight'],max(roots.values()))
    emit(h=h,counts=dict(counts),status='exact')

def basis():
    # Project a stationary iid cell of three-wire gates on its product.
    words=list(product(range(3),repeat=4))
    bits=[(1,1,1),(1,-1,0),(1,1,-2)]
    pool=defaultdict(list)
    for x in words:pool[action(x)].append(x)
    groups=list(pool.values())
    den=lcm(*(len(g) for g in groups))
    v=[[sum(prod(bits[k][x[i]] for i,k in enumerate(w)) for x in g)
          for g in groups] for w in words]
    val={}
    for i,a in enumerate(words):
        for j,b in enumerate(words):
            p=sum(u*t*(den//len(g)) for u,t,g in zip(v[i],v[j],groups))
            if a==b:p-=den*prod((3,2,6)[x] for x in a)
            if p:val[a,b]=p
    assert all(v==val[b,a] and any(a) and any(b) for (a,b),v in val.items())
    # For six sites, outside basis coefficients must agree by tensor orthogonality.
    hist=Counter()
    changes=0
    for start in range(3):
        for a,b in val:
            for ext in product(range(3),repeat=2):
                U=ext[:start]+a+ext[start:]
                V=ext[:start]+b+ext[start:]
                for q in (min,max):
                    i,j=(q(x for x,t in enumerate(w) if t) for w in (U,V))
                    if i!=j:
                        changes+=1
                        assert start<=i<start+4 and start<=j<start+4
                    hist[abs(i-j)]+=1
    assert changes>0
    emit(width=3,slots=6,local_entries=len(val),moved=changes,displacement=dict(hist),
         denominator=den)

def adjoint():
    words=list(product(range(3),repeat=5))
    buckets=defaultdict(list)
    for u in words:
        for i in range(2):buckets[i,u[:i],action(u[i:i+4]),u[i+4:]].append(u)
    lookup={(i,u):cell for (i,*_),cell in buckets.items() for u in cell}
    def apply(i,f):
        g={}
        for u in words:
            if u not in g:
                c=lookup[i,u]
                value=sum(f[x] for x in c)/len(c)
                for x in c:g[x]=value
        return g
    def step(f):
        l,r=apply(0,f),apply(1,f)
        return {u:(2*f[u]+l[u]+r[u])/4 for u in words}
    f={x:Q((-1)**(x[0]+x[2]*x[3]+x[-1])) for x in words}
    g={x:Q((x[0]+x[1]*x[-1])%3) for x in words}
    def dot(u,v):return sum(u[x]*v[x] for x in words)
    n=diff=0
    for i in range(2):
        af=apply(i,f)
        s,t=f,g
        for ell in range(6):
            assert dot(af,g)==dot(f,apply(i,t))
            diff+=int(apply(i,s)!=af)
            n+=1
            af,s,t=step(af),step(s),step(t)
    assert diff>0
    emit(width=3,slots=5,adjoint_trials=n,noncommuting=diff)

def fourier():
    n=5
    def c(v,x):return (-1)**((v&x).bit_count())
    L=list(range(1<<n))
    p=[1+((x*x+3*x)%11) for x in L]
    total=sum(p)
    val=[sum(p[x]*c(y,x) for x in L) for y in L]
    bad=0
    for a,b in product(L,repeat=2):
        hist=Counter()
        for x in L:hist[c(a,x),c(b,x)]+=p[x]
        for s,t in product((-1,1),repeat=2):
            assert 4*hist[s,t]==total+s*val[a]+t*val[b]+s*t*val[a^b]
        assert sum(abs(4*hist[s,t]-total) for s,t in product((-1,1),repeat=2))<=4*(abs(val[a])+abs(val[b])+abs(val[a^b]))
        bad+=int(min(v.bit_count() for v in (a,b,a^b))<n/4)
    emit(k=n,r=2,matrices=len(L)**2,fail_distance=bad)
if __name__=="__main__":
    for h in (5,6,7,9,13,16):placements(h)
    basis()
    adjoint()
    fourier()
