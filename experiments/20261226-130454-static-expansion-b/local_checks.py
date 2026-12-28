"""Exact functionality checks. Coordinates are transparent integer pairs, no cryptographic security test."""
from itertools import permutations, product, combinations
from fractions import Fraction as Q
from math import comb, factorial
from collections import defaultdict, Counter
import json
from sharp import permutation,compose


def emit(**k):
    print(json.dumps(k),flush=True)


def reflections(q):
    # Formal direct sum coordinates (subgroup coordinate, bit coset).
    # All states are transparent, so the checks concern identities only.
    G=list(product(range(q),range(q)))
    A=list(product(range(q),range(2)))
    def ref(x,z):
        return ((x[0]-z[0])%q,(x[1]-z[1])%q)
    maps={x:tuple(G.index(ref(x,z)) for z in G) for x in A}
    assert all(compose(f,f)==tuple(range(q*q)) for f in maps.values())
    assert len(set(maps.values()))==2*q
    fibers=defaultdict(set)
    for w in product(A,repeat=4):
        a,b,c,d=map(maps.get,w)
        t=compose(compose(a,b),compose(c,d))
        assert t==compose(compose(c,b),compose(a,d))
        fibers[t].add(w)
    def adjust(w,s):
        return tuple(v if (s+j)%2==0 else ((-v[0])%q,1-v[1]) for j,v in enumerate(w))
    checks=0
    for s in (0,1):
        for t,ws in fibers.items():
            w=min(ws)
            z=adjust(w,s)
            # Every starting point gets exactly the same count law under
            # independent random shuffles and uniform subgroup changes.
            k=sum(b for r,b in z)
            h=sum(r for r,b in z)%q
            for v in ws:
                y=adjust(v,s)
                assert sum(b for r,b in y)==k and sum(r for r,b in y)%q==h
            assert len(ws)==comb(4,k)*q**3
            results=Counter()
            for u in permutations(z):
                for abc in product(range(q),repeat=3):
                    coin=abc+((-sum(abc))%q,)
                    results[adjust(tuple(((r+t)%q,b) for (r,b),t in zip(u,coin)),s)]+=1
            assert set(results)==ws and set(results.values())=={factorial(k)*factorial(4-k)}
            checks+=sum(results.values())
    emit(check="public_refill",q=q,letters=len(A),words=len(A)**4,parities=2,fibers=len(fibers),
         shuffle_draws=checks)


def erasure(length,q):
    # Uniform redraw of subgroup values at fixed window sum. At most
    # q^(length-1) states. Prefixes that have been overwritten are free.
    count=0
    for sched in permutations(range(length-3)):
        for root in product(range(q),repeat=length):
            law={root:1}
            for start in sched:
                out=Counter()
                for w,v in law.items():
                    total=sum(w[start:start+4])%q
                    for a in product(range(q),repeat=3):
                        change=a+((total-sum(a))%q,)
                        out[w[:start]+change+w[start+4:]]+=v
                law=out
            assert len(law)==q**(length-1) and len(set(law.values()))==1
            assert {sum(w)%q for w in law}=={sum(root)%q}
            count+=1
    emit(check="erasure",length=length,q=q,schedules=factorial(length-3),roots_and_schedules=count)


def signs(n,t):
    # Compute correlations from the actual bit chain by integer powers.
    w=n-3
    states=list(product((-1,1),repeat=n))
    kernel={}
    def shuffle(y,i):
        return Counter(y[:i]+v+y[i+4:] for v in permutations(y[i:i+4]))
    for y in states:
        row=Counter({y:24*w})
        for i in range(w):
            row.update(shuffle(y,i))
        assert sum(row.values())==48*w
        kernel[y]=row
    col={y:y for y in states}
    for _ in range(t):
        col={y:tuple(sum(c*col[z][j] for z,c in row.items()) for j in range(n)) for y,row in kernel.items()}
    difference=0
    for x in states:
        for i in range(w):
            for y,m in shuffle(x,i).items():
                difference+=m*sum(x[j]*(col[x][j]-col[y][j]) for j in range(i,i+4))
    gap=Q(difference,24*len(states)*w*4*(48*w)**t)
    ident=[[int(i==j) for j in range(n)] for i in range(n)]
    B=[[8*w*ident[i][j] for j in range(n)] for i in range(n)]
    for s in range(w):
        for i,j in product(range(s,s+4),repeat=2):
            B[i][j]+=1-4*(i==j)
    def mul(a,b):
        return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]
    mat=ident
    for _ in range(t):
        mat=mul(B,mat)
    after=mul(B,mat)
    trace=Q(sum(8*w*mat[i][i]-after[i][i] for i in range(n)),2*(8*w)**(t+1))
    assert trace==gap and gap>0
    emit(check="shuffled_sign",length=n,attempts=t,exact_gap=[gap.numerator,gap.denominator])


def drift_coefficients(L,h):
    # Formal power series from (1+z^2)E''+z E'-E/h^2=0 for
    # E=exp(asinh(z)/h). Form the approximation with exact rationals.
    b=[Q(1),Q(1,h)]
    for i in range(L-1):
        b.append((Q(1,h*h)-i*i)*b[i]/((i+2)*(i+1)))
    ts=4*h*L
    c=defaultdict(Q)
    for k in range(1,L+1):
        for j in range(k+1):
            c[ts+h*(k-2*j)]-=b[k]*comb(k,j)*(-1)**j/(2**k)
    assert sum(c.values())==0 and sum(map(abs,c.values()))<=Q(8,h)
    assert min(c)>=ts-h*L and max(c)<=ts+h*L
    worst=0
    for j in range(65):
        x=Q(j,64)
        val=sum(u*x**i for i,u in c.items())
        e=abs(val-(1-x)*x**ts)
        assert e<=Q(9,2**L)
        worst=max(e,worst)
    emit(check="filter",degree=L,h=h,grid=65,coef_count=len(c),approx_max_error=float(worst))


def physical():
    n=11
    a,c,b,e=[permutation(s,n) for s in ("abc","dae","fgh","ijk")]
    assert compose(a,c)!=compose(c,a)
    assert compose(compose(a,b),compose(c,e))!=compose(compose(c,e),compose(a,b))
    # Code and distance check on literal interchanges with unoccupied guard.
    x=a,b
    words=[]
    for msg in product((0,1),repeat=4):
        words.append(tuple(y for bit in msg for _ in range(3) for y in (x if not bit else x[::-1])))
    distance=min(sum(a!=b for a,b in zip(u,v)) for u,v in combinations(words,2))
    assert distance==6
    emit(check="block_obstruction_and_code",width=n,state_count=2**n,
         commutation_failure=True,codewords=len(words),min_distance=distance)


if __name__=="__main__":
    for q in (5,7,11):
        reflections(q)
    for n,q in ((5,2),(6,2),(7,2),(5,3)):
        erasure(n,q)
    for n in range(4,8):
        for t in ((0,1,7) if n==4 else (0,1,7,n**3)):
            signs(n,t)
    for L,h in product((1,4,12,24,48),(1,3,7)):
        drift_coefficients(L,h)
    physical()
