"""Identity collision lower bounds, path normalization and reverse coloring."""
from itertools import product, combinations
from collections import defaultdict, Counter
from fractions import Fraction as F
from math import comb
from carrier import conj
from check import emit, identities, evaluate


def labelset(w):
    return {i for t in w for i in t}


def free(w):
    deg=Counter(x for t in w for x in t)
    return {t for t,k in Counter(w).items() if k==2 and all(deg[x]==2 for x in t)}


def collision_counts(w):
    # At stage j the mass arriving at x is the sum over all i<j.
    # Common power of two denominator for fast exact arithmetic.
    scale=1
    mass=0
    flow=Counter()
    for t in w:
        mass=2*(mass+flow[t])
        updated=Counter({t:2*scale})
        for x,p in flow.items():
            updated[x]+=p
            updated[conj(t,x)]+=p
        scale*=2
        flow=updated
    return F(mass,scale)


def decision_tail(w,weights):
    rows={(x,0):p for x,p in weights.items()}
    for t in w:
        after=Counter()
        for (x,r),mass in rows.items():
            if x in t:
                for y in t:
                    after[y,r+1]+=mass/2
            else:
                after[x,r]+=mass
        rows=after
    return [sum((p for (x,r),p in rows.items() if r>=h),F(0)) for h in range(len(w)+1)]


def bounds(w,W):
    labels=labelset(w)
    v,r=len(labels),len(w)
    assert W**v>=F(v,2)**v/2**(4*r)
    q=decision_tail(w,{x:F(1,v) for x in labels})
    local=[decision_tail(w[i+1:],{x:F(1,2) for x in t})+[F(0)]*(i+1)
           for i,t in enumerate(w)]
    for h in range(r+1):
        assert q[h]**2/v <= q[h]/2**h+W/v
        a=[row[h] for row in local]
        assert sum(x*x for x in a)/v<=sum(a)/2**h+W
        assert sum(q[h+1:])==F(2,v)*sum(a)


def spellings(w):
    old=free(w)
    for i,j in combinations([p for p,t in enumerate(w) if t not in old],2):
        for tape in product((0,1),repeat=j-i-1):
            v=list(w)
            for loc,b in enumerate(tape,i):
                x,t=v[loc:loc+2]
                v[loc:loc+2]=(t,conj(t,x)) if b else (conj(x,t),x)
            if v[j-1]==v[j]:
                yield i,j,tape,tuple(v)


def release(n,w):
    used=labelset(w)
    old=free(w)
    core=tuple(t for t in w if t not in old)
    W=collision_counts(core)
    assert W>0
    col=Counter()
    for i,j,tape,v in spellings(w):
        t=v[j]
        rem=v[:j-1]+v[j+1:]
        assert set(t)&labelset(rem)
        assert not labelset(rem)-used and evaluate(n,rem)==tuple(range(n))
        for new in combinations(sorted(set(range(n))-used),2):
            out=v[:i]+(new,)+v[i:j-1]+(new,)+v[j+1:]
            assert old<free(out) and new in free(out)
            assert all(x==out[k] for k,x in enumerate(w) if x in old)
            assert evaluate(n,out)==tuple(range(n))
            # Undo by reading the two colored slots, then the original
            # color and tape. Intermediate noncommuting gates are literal.
            back=list(out[:i]+out[i+1:j]+(t,t)+out[j+1:])
            assert tuple(back)==v
            for loc in reversed(range(i,j-1)):
                u,z=back[loc:loc+2]
                back[loc:loc+2]=(conj(u,z),u) if tape[loc-i] else (z,conj(z,u))
            assert tuple(back)==w
            col[out]+=F(1,2**len(tape)*comb(n-len(used),2))/W
    assert sum(col.values())==1
    return col


def cases(n,m):
    words=identities(n,m)
    W={w:collision_counts(w) for w in words}
    verified=0
    small=set()
    columns=Counter()
    for w in sorted(words):
        # Compress relabelings only for repeated tail tests.
        names={}
        representative=tuple(tuple(sorted(names.setdefault(x,len(names)) for x in e)) for e in w)
        if representative not in small:
            small.add(representative)
            bounds(w,W[w])
        if len(free(w))*2<m:
            # Add two unused labels for the finite coloring test.
            columns.update(release(n+2,w))
            verified+=1
    emit('release',n=n,m=m,words=len(W),distinct_tail_checks=len(small),
         min_W=str(min(W.values())),min_vW=str(min(len(labelset(w))*x for w,x in W.items())),
         checked_rows=verified,augmented_degree=n+2,partial_columns=len(columns),
         largest_partial_column=str(max(columns.values(),default=F(0))))


def butterfly(layers):
    n=2**layers
    w=tuple((a,a^b) for b in [1<<i for i in range(layers)]+[n-1]
            for a in range(n) if a<(a^b))
    assert evaluate(n,w)==tuple(range(n))
    W=collision_counts(w)
    assert W==1
    emit('butterfly',n=n,r=len(w),W=str(W),vW=str(n*W))


if __name__=='__main__':
    for n,m in [(2,4),(3,4),(3,6),(4,4),(4,6)]:
        cases(n,m)
    for l in range(1,8):
        butterfly(l)
