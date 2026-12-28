"""Deterministic finite checks of prefix information, erasures and binary outputs."""
import itertools as it
import math
from collections import Counter, defaultdict
from fractions import Fraction as Q
import json
from erasure import eye,linear,product,mult,projects,matrix
from records import action,blocks
from location import power

def emit(**x):
    print(json.dumps(x),flush=True)

# For exact posterior factorizations use two-site swaps on four binary slots.
# A tick has one fair ringing coin at each of three starts. At a ring
# swap with probability 1/2. Tokens distinguish an absent ring and a hold.
coins = [0,0,1,2]
per_tick = list(it.product(coins,repeat=3))
starts = list(it.product(range(2),repeat=4))
def tick(x,p):
    z=list(x)
    rec=None
    for j,c in enumerate(p):
        if not c:continue
        old=z[j:j+2]
        if c==2:z[j:j+2]=old[::-1]
        if j==1:rec=tuple(old+z[j:j+2])
    return tuple(z),rec

def ent(C):
    n=sum(C.values())
    return sum(k*math.log(n/k) for k in C.values())/n

def marginal(C,fn):
    d=Counter()
    for x,n in C.items():d[fn(*x)]+=n
    return d

def information(C,i,j,g=lambda *x:0):
    def entropy(*functions):
        return ent(marginal(C,lambda *x:tuple(f(*x) for f in functions)))
    return entropy(i,g)+entropy(j,g)-entropy(i,j,g)-entropy(g)

def tensor(C,l,r,c):
    T=marginal(C,lambda *x:(l(*x),r(*x),c(*x)))
    L=marginal(T,lambda a,b,c:(a,c))
    R=marginal(T,lambda a,b,c:(b,c))
    D=marginal(T,lambda a,b,c:c)
    for (a,b,z),n in T.items():
        assert n*D[z]==L[a,z]*R[b,z]
    return len(T)

def tick_posterior():
    one=Counter(per_tick)
    traces=Counter()
    for x in starts:
        for p,a in one.items():
            v,r=tick(x,p)
            for q,b in one.items():
                y,s=tick(v,q)
                traces[x,p,v,r,y,s]+=a*b
    assert sum(traces.values())==16*64**2
    xp=lambda x,p,v,r,y,s:(x,p[1],r,y,s)
    left=lambda x,p,v,r,y,s:p[0]
    right=lambda x,p,v,r,y,s:p[2]
    endpoint=lambda x,p,v,r,y,s:(s,y)
    lcount=tensor(traces,left,right,xp)
    vleft=lambda x,p,v,r,y,s:v[:2]
    vright=lambda x,p,v,r,y,s:v[2:]
    vcount=tensor(traces,vleft,vright,endpoint)
    local=0
    for j,gate in ((0,left),(2,right)):
        sees=lambda x,p,v,r,y,s:(x[j:j+2],p[1],r,y[j:j+2],s)
        outside=lambda x,p,v,r,y,s:(x,p[2-j],y)
        local+=tensor(traces,gate,outside,sees)
    # Reproduce the information calculation separately on each side.
    for j,gate,vpart,other in ((0,left,vleft,vright),(2,right,vright,vleft)):
        xpart=lambda x,p,v,r,y,s:x[j:j+2]
        outer=lambda x,p,v,r,y,s:(x,p[1],p[2-j])
        prior=lambda x,p,v,r,y,s:(x,p[1],p[2-j],r)
        after=lambda x,p,v,r,y,s:(s,y,r)
        observed=lambda x,p,v,r,y,s:(s,y,r)
        cost=information(traces,gate,endpoint,prior)
        av=information(traces,vpart,endpoint)
        ax=information(traces,xpart,endpoint)
        both=information(traces,lambda x,p,v,r,y,s:v,endpoint)
        assert abs(both-av-information(traces,other,endpoint))<1e-10
        assert abs(cost-both+information(traces,prior,endpoint))<1e-10
        assert cost<=av-ax+information(traces,xpart,other)+1e-10
        rfee=ent(marginal(traces,lambda x,p,v,r,y,s:r))
        assert information(traces,gate,observed,outer)<=av-information(traces,xpart,after)+3*rfee+1e-10
    emit(check="tick posterior and conditional entropy",states=len(starts),weighted_paths=sum(traces.values()),
         observations=len(traces),posterior=lcount,split=vcount,local=local,entropy="float 1e-10")
    for t in (2,3,4):
        for choices in (2,3):
            for h in range(1,t+1):
                freq=Counter()
                for pick in it.combinations(range(t*choices),h):
                    if len({x//choices for x in pick})==h:
                        freq[tuple(x%choices for x in pick)]+=1
                assert len(freq)==choices**h and set(freq.values())=={math.comb(t,h)}
    emit(check="conditional law of chronological starts",clock_sizes=[2,3,4],possible_starts=[2,3],cases=18)

def mask():
    words=list(it.product(range(3),repeat=5))
    cells=blocks(map(action,words))
    groups=[[(w[:i],action(w[i:i+4]),w[i+4:]) for w in words] for i in range(2)]
    checks=images=terms=0
    gap=Q(0)
    for cell in cells:
        n=len(cell)
        I=eye(n)
        L=[projects(blocks([g[i] for i in cell])) for g in groups]
        K=linear((Q(1,2),I), (Q(1,4),L[0]),(Q(1,4),L[1]))
        for R,c in ((L,Q(1,96)),([linear((Q(1,2),I),(Q(1,2),A)) for A in L],Q(1,2))):
            B=linear((Q(1,2),R[0]),(Q(1,2),R[1]))
            noise=linear((c,I))
            active=[linear((1,A),(-1,noise)) for A in R]
            assert min(z for A in active for row in A for z in row)>=0
            assert all(sum(row)==1-c for A in active for row in A)
            for h in (1,2,3):
                marginal=mult(power(B,h),K)
                signed={}
                Z=linear((0,I))
                for signs in it.product(range(2),repeat=h):
                    actual=mult(*(R[s] for s in signs),K)
                    recovered=linear((0,I))
                    for a in it.product(range(2),repeat=h):
                        D=mult(*[active[s] if keep else noise for s,keep in zip(signs,a)],K)
                        assert all(sum(row)==c**(h-sum(a))*(1-c)**sum(a) for row in D)
                        reduced=(a,tuple(s for s,keep in zip(signs,a) if keep))
                        assert D==signed.setdefault(reduced,D)
                        recovered=linear((1,recovered),(1,D))
                        terms+=1
                    assert actual==recovered
                    Z=linear((1,Z),(Q(1,2**h),actual))
                    # exact positivity and no absolute continuity mistakes
                    for row,ref in zip(actual,marginal):
                        gap=max(gap,max(abs(x-y) for x,y in zip(row,ref)))
                        assert all(p<=2**h*q for p,q in zip(row,ref))
                        images+=len(row)
                assert Z==marginal
                checks+=1
    assert gap
    emit(check="conditional erasure on actual three-wire words",cells=len(cells),tests=checks,
         histories=terms,entries=images,positive_difference=str(gap))

def mul(a,b,f):
    p=0
    n=f.bit_length()-1
    while b:
        if b&1:p^=a
        a<<=1
        if a>>n:a^=f
        b>>=1
    return p

def codes():
    tested=dual=independence=0
    for f in (7,11,19):
        n=f.bit_length()-1
        for h in range((1<<(n-1))+1,(1<<n)+1):
            for k in range(1,min(6,h)):
                col=[]
                for x in range(h):
                    v,t=0,1
                    for _ in range(k):
                        v=(v<<n)|t
                        t=mul(t,x,f)
                    col.append(v)
                span={0:0}
                for i,v in enumerate(col):
                    nxt={}
                    for y,m in list(span.items()):
                        r=y^v
                        u=m|(1<<i)
                        assert r or u.bit_count()>k
                        nxt[r]=u
                    span.update(nxt)
                for s in range(1,1<<h):
                    y=0
                    for i,v in enumerate(col):
                        if (s>>i)&1:y^=v
                    if not y:
                        assert s.bit_count()>k
                        dual+=1
                    if s.bit_count()<=k:independence+=1
                tested+=1
    emit(check="binary Vandermonde projection",lengths=[3,16],polynomials=[7,11,19],
         codes=tested,nonzero_outputs_checked=dual,low_weights=independence)
    # All real sign characters. Count retention under the random restrictions.
    count=0
    for h in range(1,9):
        for s in range(1<<h):
            for c in (Q(1,96),Q(1,2)):
                keep=sum(c**(h-z.bit_count())*(1-c)**z.bit_count()
                         for z in range(1<<h) if (s&z)==s)
                assert keep==(1-c)**s.bit_count()
                count+=1
    emit(check="Fourier weights for the two masks",identities=count)

def determinant(A):
    if not A:return 1
    return sum((-1)**j*t*determinant([r[:j]+r[j+1:] for r in A[1:]]) for j,t in enumerate(A[0]) if t)

def cyclic():
    # Shortened codes for p=2,3,5, with a separate free first position.
    # Hamming parity checks over F2 have distinct nonzero columns.
    # Over F3 use the four points of the projective line on the final four sites.
    # Over F5 use an ordinary degree-one polynomial on the same four sites.
    sets={
        2: [[0,1,1,1,0,0,0],[0,1,0,0,1,1,0],[0,0,1,0,1,0,1]],
        3: [[0,1,0,1,1,0,0],[0,0,1,1,-1,0,0],[0,1,-1,0,0,1,1]],
        5: [[0,0,1,2,3,4,0],[0,1,1,1,1,1,0],[0,0,0,0,1,2,1]]
    }
    # Pick a common number of good rows. The third row is admitted only
    # after checking distance and independence for a given prime.
    for p,A in sets.items():
        for z in it.product(range(p),repeat=len(A)):
            if not any(z):continue
            v=[sum(x*y for x,y in zip(z,c))%p for c in zip(*A)]
            assert sum(bool(y) for y in v)>=3,(p,z,v)
        basis=[[1,0,0,0,0,0,0]]+A
        for js in it.combinations(range(1,7),3):
            full=basis+[[int(j==i) for j in range(7)] for i in js]
            if determinant(full)%p:
                sets[p]=full
                break
        assert len(sets[p])==7
    total=0
    for m in (2,4,6,8,9,10,12,15,18,20,25,30):
        mods={p:p for p in sets if m%p==0}
        for p in mods:
            while m%(mods[p]*p)==0:mods[p]*=p
        assert math.prod(mods.values())==m
        F=[[next(x for x in range(m) if all((x-sets[p][i][j])%a==0 for p,a in mods.items()))
            for j in range(7)] for i in range(7)]
        assert F[0]==[1,0,0,0,0,0,0]
        assert math.gcd(determinant(F),m)==1
        for z in it.product(range(m),repeat=3):
            if not any(z):continue
            v=[sum(x*y for x,y in zip(z,c))%m for c in zip(*F[1:4])]
            assert sum(bool(y) for y in v[1:])>=3
            total+=1
    emit(check="whole-start projection and complement",matrices=12,moduli=[2,4,6,8,9,10,12,15,18,20,25,30],
         lengths=[7],nonzero_row_combinations=total)

if __name__=="__main__":
    if not __debug__:raise RuntimeError("Enable assertions")
    tick_posterior()
    mask()
    codes()
    cyclic()
