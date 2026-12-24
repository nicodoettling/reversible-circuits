"""Exact small checks for ordinary.tex, with arbitrary and repeated suffixes."""
import json
from itertools import product, combinations, permutations
from functools import lru_cache
from fractions import Fraction as F


def emit(kind, **v):
    print(json.dumps({"case":kind, **v}, sort_keys=True))


def count(w, groups=(), before=None):
    """Count all extensions, optionally contracting the indicated consecutive tuples."""
    start = {i:j for j,cc in enumerate(groups) for i in cc}
    ids = []
    m = len(groups)
    for i in range(len(w)):
        ids.append(start.get(i,m))
        m += i not in start
    prev = [0]*m
    last = {}
    for i,g in enumerate(w):
        for v in g:
            if v in last and last[v] != ids[i]:
                prev[ids[i]] |= 1<<last[v]
            last[v] = ids[i]
    if before:
        i,j = before
        prev[ids[j]] |= 1<<ids[i]

    @lru_cache(None)
    def visit(s):
        if not s:
            return 1
        z = s
        k = 0
        while z:
            x = z & -z
            if prev[x.bit_length()-1] & s == 0:
                k += visit(s-x)
            z -= x
        return k

    return visit((1<<m)-1)


def family(p,l,r,t):
    def system(b,h,s):
        items = [(b,s+i,s+10+i) for i in range(p-1)]
        return items+[(b+1,s+h-1 if h else s+9,s+19)]
    P = system(0,l,10)
    Q = system(2,r,40)
    S,A,B,D=(0,2,70),(1,0,71),(3,2,72),(0,2,73)
    X,Y=[F(count(v),count(v[:-1])) for v in (P,Q)]
    b=F(p,2*(2*p-1))
    u,v=1000,1001
    extra = [[(100+20*k,101+20*k+i,110+20*k+i) for i in range(4)] for k in range(t-1)]
    def seal(w):
        wires = sorted({a for g in w for a in g})
        return w + [(71,72,70),(70,u,v)] + [(s[0][0],u,v) for s in extra] + [
            (u,v,i) for i in wires for _ in range(2)]
    base=P+Q
    W=seal(base+[S,A,B])
    V=[seal(base+tail+sum(extra,[])) for tail in ([S,A,D,B],[S,B,D,A])]
    groups = [tuple(range(2*p+4*k,2*p+4*k+4)) for k in range(t)]
    alphabet=[S,A,B,(2,40,501),(u,v,70),(2001,2002,2003)]
    tails=0
    mx=0
    for tail in product(alphabet,repeat=2):
        w=W+list(tail)
        assert F(count(w,before=(2*p+1,2*p+2)),count(w))-F(1,2)==(
            (X-Y)/(4*(2*X*Y+F(3,2)*(X+Y)+6*b)))
        N=[count(z+list(tail)) for z in V]
        C=[count(z+list(tail),groups) for z in V]
        assert C[0] == C[1] > 0
        margin=F(N[1]-N[0],2*sum(N))
        assert margin==(Y-X)/(2*(2*X*Y+2*(X+Y)+8*b))
        assert min(C)*len(V[0])**len(V[0])>=max(N)
        tails+=1
        mx=max(mx,max(N))
    emit("tail",p=p, t=t,X=str(X),Y=str(Y),tails=tails,margin=str(margin),
         largest_count=mx, slots=len(V[0])+2)


def untouched():
    # Project each group to 4 distinct letters with independent private targets.
    # A position is isolated from changes if no proposed interval touches it.
    # Check every pair of proposed starts against the invariant of the product
    # at all untouched positions. Add copies of special names after two guards.
    a=tuple(range(8))
    b=(1,3,2,0,7,6,5,4)
    guard=(8,9)
    total=possible=0
    for tail in product(range(8),repeat=2):
        w,z=a+guard+tail,b+guard+tail
        # The two guards here are fixed symbols in this restricted model.
        for i,j in product(range(len(w)-3),repeat=2):
            total+=1
            changed=set(range(i,i+4))|set(range(j,j+4))
            if any(w[k]!=z[k] or sorted(w[:k])!=sorted(z[:k])
                   for k in range(len(w)) if k not in changed):
                continue
            if any(sorted(w[l:r])!=sorted(z[l:r]) for l,r in [(min(i,j),max(i,j)+4)]):
                continue
            possible+=1
            assert sorted((i,j))==[0,4]
    assert possible==128
    emit("untouched",pairs=total,possible=possible)
    for t in range(1,21):
        assert [(a,b) for a,b in product(range(4*t+1),repeat=2)
                if 2*a<=b and 2*b<=a]==[(0,0)]
    emit("target charging",lags=20)


if __name__=="__main__":
    for N in [(2,0,1,1),(2,0,1,2),(3,1,2,2),(3,2,1,3),(3,0,0,1)]:
        family(*N)
    untouched()
