"""Exact local proof checks on finite positive Toffoli alphabets."""
from collections import Counter
from fractions import Fraction as Q
import importlib.util
from itertools import combinations, permutations, product
from json import dumps
from math import comb
from pathlib import Path


file = Path(__file__).resolve().parents[1] / '20261221-141808-unmarked-clock' / 'check.py'
spec = importlib.util.spec_from_file_location('clockproof',file)
clockproof = importlib.util.module_from_spec(spec)
spec.loader.exec_module(clockproof)
sig=clockproof.signature


def emit(case, **data):
    print(dumps(dict(test=case, **data),sort_keys=True))


def weight():
    for n in range(3,10):
        d=n*comb(n-1,2)
        gates=[(i,j,k) for i,j in combinations(range(n),2) for k in range(n) if k not in (i,j)]
        assert len(gates)==d
        for x in range(1<<n):
            a=x.bit_count()
            delta=Counter()
            for i,j,k in gates:
                z=x^((((x>>i)&(x>>j))&1)<<k)
                delta[z.bit_count()-a]+=1
            assert delta[-1]==comb(a,2)*(a-2)
            assert delta[1]==comb(a,2)*(n-a)
        emit('weight transition',n=n,states=1<<n,gates=d)
    for n in (26,28,30,40,52,80,100,200):
        for a in range(n//8+(n%8>0),7*n//8+1):
            p=min(a,n-a)
            assert Q(p*(p-1),n*(n-1))>=Q(1,128)
        h=3*n//4
        for a in range(h+1,n+1):
            assert Q(a*(a-1)*(2*a-n-2),n*(n-1)*(n-2))>Q(1,8)
        assert Q(n**4+2,n*comb(n-1,2))>=2*n
        emit('quantitative phase',width=n,hit=h)


def phase():
    for m in (4,5,6):
        c=clockproof.Chain(m)
        f=[int((x*x+2*x)%5<2) for x in range(c.n)]
        perm=[sig(w)[7] for w in c.words]
        align=[2*(v&1)+((v>>1)&1) for v in perm]
        def layer(v):
            out=v[:]
            for i in range(c.w):
                v1=c.proj(out,i)
                for x in range(c.n):
                    if i%4==align[x]:
                        assert all(align[x]==align[y] and perm[x]==perm[y] for y in c.R[i][x])
                        out[x]=v1[x]
            return out
        z=layer(f)
        assert layer(z)==z and sum(z)==sum(f)
        g=[int(x%7<3) for x in range(c.n)]
        assert sum(a*b for a,b in zip(z,g))==sum(a*b for a,b in zip(f,layer(g)))
        emit('native layer',length=m,words=c.n,aligned=dict(Counter(align)))
    # With three wires the all-ones image weights are 2 or 3. Study each
    # positive-probability phase on its own supporting orbit.
    c=clockproof.Chain(5)
    inv={x:i for i,x in enumerate(c.words)}
    perms=list(permutations(range(3)))
    def label(x,p):
        return inv[tuple(p[i] for i in c.words[x])]
    def phase_id(x):
        v=sig(c.words[x])[7]
        return 2*(v&1)+((v>>1)&1)
    for mark in range(c.w):
        for t in (0,1,2):
            f=[int((i*i+i//7)%13<5) for i in range(c.n)]
            w=[int((i*i+i//3)%11<6) for i in range(c.n)]
            g=c.powers(f,t)[-1]
            rw=c.proj(w,mark)
            rg=c.proj(g,mark)
            left=right=zero=Q(0)
            for x in range(c.n):
                q=sum(phase_id(label(x,p))==mark for p in perms)
                if not q:
                    continue
                left+=w[x]*(g[x]-rg[x])
                for p in perms:
                    a=label(x,p)
                    if phase_id(a)!=mark:
                        continue
                    assert all(phase_id(z)==mark for z in c.R[mark][a])
                    right+=(w[x]-rw[x])*g[x]/q
                    zero+=(w[x]-rw[x])*rg[x]/q
            assert left==right and zero==0
            emit('relabeling',mark=mark,t=t,supported_signed_mass=str(left))


def extract():
    for n,k in [(5,1),(6,2),(7,1),(8,2),(9,3)]:
        hist=Counter()
        meta={}
        edges=0
        for x in product(range(3),repeat=n):
            chosen=tuple((j,x[j]) for j in range(0,n-1,2) if x[j]==x[j+1])[:k]
            if len(chosen)<k:
                hist['fallback']+=1
                continue
            hist['extracted']+=1
            drop={j+l for j,a in chosen for l in (0,1)}
            q=tuple(x[j] for j in range(n) if j not in drop)
            letters=list(x)
            idx=list(range(n))
            seq=[]
            for h,(j,a) in enumerate(chosen):
                assert tuple(letters[j:j+2])==(a,a)
                for r in range(j,2*h,-1):
                    old=letters[r-1:r+2]
                    new=old[1:]+old[:1]
                    seq.append((r-1,old,new))
                    letters[r-1:r+2]=new
                    idx[r-1:r+2]=idx[r:r+2]+[idx[r-1]]
                seq.append((2*h,[a,a],[0,0]))
                letters[2*h:2*h+2]=[0,0]
            assert tuple(letters)==(0,0)*k+q and sig(letters)==sig(x)
            assert tuple(x[j] for j in idx[2*k:])==q
            rec=list(q)
            for j,a in chosen:
                rec[j:j]=[a,a]
            assert tuple(rec)==x
            key=tuple((s,len(a)) for s,a,b in seq)
            assert meta.setdefault(chosen,key)==key
            for s,a,b in seq:
                assert sig(a)==sig(b) and max(0,s+len(a)-4)<=min(s,n-4)
                edges+=1
        assert hist['extracted']==sum(comb(n//2,h)*3**h*6**(n//2-h)*3**(n%2)
                                      for h in range(k,n//2+1))
        assert len(meta)<=comb(n//2,k)*3**k
        emit('extract pairs',length=n,k=k,checked_edges=edges,descriptors=len(meta),**hist)


def conditional():
    c=clockproof.Chain(6)
    index={x:i for i,x in enumerate(c.words)}
    f=[int((i*i+i//9)%13<5) for i in range(c.n)]
    values=c.powers(f,2)[-1]
    total=0
    for a in range(3):
        mass=[Q(0)]*3
        for q in product(range(3),repeat=4):
            x=q[:2]+(a,a)+q[2:]
            y=q[:1]+(a,a)+q[1:]
            if q[0]==q[1]:
                continue
            i,j=index[x],index[y]
            # One selected pair sliding over its left neighbor.
            assert j in c.R[1][i]
            average=sum(values[v] for v in c.R[1][i])/len(c.R[1][i])
            wt=Q(1,c.n)*(1+(index[x]%2))
            mass[0]+=wt*(values[i]-values[j])
            mass[1]+=wt*(values[i]-average)/c.w
            mass[2]+=wt*(values[j]-average)/c.w
            total+=1
        assert mass[0]==c.w*(mass[1]-mass[2])
        emit('selected edge',letter=a,mass=str(mass[0]),cumulative_cases=total)


def parameters():
    for gamma in (Q(1,2),Q(1,4),Q(1,7)):
        p=3//gamma+1
        rho=gamma/8
        delta=gamma/2
        assert 4*rho<gamma and Q(3,p)<gamma and delta<gamma
        for s in (2,7,31):
            assert s**(3*gamma.denominator)<s**(p*gamma.numerator)
        emit('budget',gamma=str(gamma),p=p,rho=str(rho),delta=str(delta))
    for t in (1,2,7):
        # The strict far threshold is needed even on a line.
        extra=5
        for gap in (0,1):
            center=2*t+extra+gap
            assert (abs(center-t-extra)<=t)==(gap==0)
        emit('distance threshold',t=t,slack=extra)


if __name__=="__main__":
    weight()
    phase()
    extract()
    conditional()
    parameters()
