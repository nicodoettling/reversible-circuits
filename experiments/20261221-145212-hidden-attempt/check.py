"""Finite exact norm, moment, schedule and time identities."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
from math import factorial as fac
from pathlib import Path
import importlib.util
import json
import sys


file = Path(__file__).resolve().parents[1] / '20261221-141808-unmarked-clock' / 'check.py'
spec = importlib.util.spec_from_file_location('clockproof', file)
clockproof = importlib.util.module_from_spec(spec)
spec.loader.exec_module(clockproof)


def report(**record):
    print(json.dumps(record, sort_keys=True, default=str), flush=True)


def plus(a,b,r=1):
    return [x+r*y for x,y in zip(a,b)]


from math import comb, prod
from collections import Counter
from itertools import combinations


def scale(a,r):
    return [x*r for x in a]


def power(f,v,m):
    for _ in range(m):
        v=f(v)
    return v


def coefficients(w,r,z):
    return {w*l*l:prod(Q(z-w*a*a, w*l*l-w*a*a)
                     for a in range(1,r+1) if a!=l) for l in range(1,r+1)}


def general_choose(x,i):
    return Q(prod(x-l for l in range(i)),fac(i))


def scalar_checks():
    for k in (1,2,4,11,101):
        w=4*k+2
        lab=Counter(i%4 for i in range(1,w+1))
        mass=Counter()
        for a,count in lab.items():
            migrate=Q(1,2*(k+1)) if a in (1,2) else 0
            mass[a]+=Q(count,w)*(1-migrate)
            mass[(a+2)%4]+=Q(count,w)*migrate
        assert set(mass.values())=={Q(1,4)}
        value={a:Q((a+1)**2,7) for a in range(4)}
        for b in (1,2):
            a=(b+2)%4
            observed=(2*k*value[a]+value[b])/(2*k+1)
            assert ((2*k+1)*observed-value[b])/(2*k)==value[a]
    report(test='balance', k=[1,2,4,11,101], classes=4)
    for r in (1,2,3,7,17,31):
        checks=0
        for w in (1,3,6,18):
            for z in (-1000,-24,-2,-1,0,1,w-1):
                c=coefficients(w,r,z)
                for k in range(r):
                    assert sum(a*general_choose(t,k) for t,a in c.items())==general_choose(z,k)
                    checks+=1
                if 0<=z<=w:
                    assert max(map(abs,c.values()))<=2
                if z<0:
                    bound=2*r*prod(1+Q(-z,w*a*a) for a in range(1,r+1))
                    assert sum(map(abs,c.values()))<=bound
        report(test='lagrange_derivatives', r=r, terms=checks)
    checks=0
    for t in range(20):
        for r in range(1,13):
            for z in [Q(-1,4),Q(0),Q(1,3),Q(1),Q(9,8)]:
                low=sum(comb(t,v)*(z-1)**v for v in range(r))
                rem=sum(comb(t-1-b,r-1)*z**b for b in range(t-r+1))
                assert z**t==low+(z-1)**r*rem
                checks+=1
    report(test='positive_remainder', identities=checks)
    for m in (1,2,7,19,63,128):
        v=[Q(comb(m,j),2**m) for j in range(m+1)]
        assert max(v)**2<=Q(2,m+1)
        for N in (1,2,5):
            for r in range(1,min(6,m)+1):
                row=v
                for _ in range(r):
                    for __ in range(N):
                        row=[Q(u+y,2) for u,y in zip(row+[0],[0]+row)]
                # Form (I-K^N)^r K^m on the monomial coefficient vector.
                diff=[Q(0)]*len(row)
                for j in range(r+1):
                    t=m+j*N
                    for a in range(t+1):
                        diff[a]+=Q((-1)**j*comb(r,j)*comb(t,a),2**t)
                assert sum(map(abs,diff))**2<=Q(4*N*N*r,m)**r
        report(test='binomial_smoothing',m=m, max_probability=max(v))


def native(length,t):
    chain=clockproof.Chain(length)
    cells=defaultdict(list)
    for i,x in enumerate(chain.words):
        cells[clockproof.signature(x)].append(i)
    cell=min(cells.values(), key=len)
    idx={x:i for i,x in enumerate(cell)}
    w=chain.w
    groups=[[[idx[j] for j in b] for b in blocks if b[0] in idx]
              for blocks in chain.blocks]

    def proj(v,i):
        out=[None]*len(cell)
        for b in groups[i]:
            mean=Q(sum(v[j] for j in b),len(b))
            for j in b:
                out[j]=mean
        return out

    def mean(v,ids):
        return [Q(sum(row),len(ids)) for row in zip(*(proj(v,i) for i in ids))]

    K=lambda v:scale(plus(v,mean(v,range(w))),Q(1,2))
    v=[Q((i*i+17*i+9)%29-8) for i in cell]
    p=[v]
    for _ in range(t+1):
        p.append(K(p[-1]))
    commutators=0
    for phase in range(min(4,w)):
        members=list(range(phase,w,4))
        k=len(members)
        i=members[0]
        Qa=lambda a:scale(plus(a,mean(a,members)),Q(1,2))
        H=lambda a:plus(Qa(a),K(a),-1)
        D=lambda a:plus(a,proj(a,i),-1)
        qm=lambda a:scale(plus(scale(Qa(a),2*k),proj(a,i),-1),Q(1,2*k-1))
        q=Q(2*k-1,2*k)
        def weighted(offset,kind):
            val=[Q()]*len(cell)
            for j in range(t):
                factor={'earlier':Q(t-1-j,comb(t,2)), 'later':Q(j,comb(t,2)),
                        'uniform':Q(1,t)}[kind]
                val=plus(val,power(K,H(p[t-1-j+offset]),j),factor)
            return val
        sol=plus(scale(weighted(1,'earlier'),Q(t,2)),
                 K(weighted(0,'earlier')),Q(1-t,2))
        sol=plus(sol,weighted(1,'later'),Q(1,2))
        assert sol==H(p[t])
        comm=plus(H(p[t]),power(K,H(v),t),-1)
        assert scale(plus(weighted(1,'uniform'),K(weighted(0,'uniform')),-1),t)==comm
        commutators+=int(any(comm))
        for j in (0,1,3,5):
            assert D(power(Qa,v,j))==scale(D(power(qm,v,j)),q**j)

        # Test the noncommutative telescope using signed interpolation on actual words.
        r=2 if length>6 else 3
        J=3
        def apply(poly):
            out=[Q()]*len(cell)
            for k0,weight in poly.items():
                out=plus(out,power(K,v,k0),weight)
            return out
        prev=v
        val=[Q()]*len(cell)
        F=lambda j,x:D(power(Qa,power(K,x,t),j))
        for j in range(J):
            z=apply(coefficients(w,r,-1-j))
            val=plus(val,D(power(Qa,H(power(K,z,t)),j)),-1)
            val=plus(val,F(j,plus(prev,K(z),-1)))
            prev=z
        val=plus(val,F(J,prev))
        assert val==F(0,v)
    report(test='native', length=length, horizon=t, size=len(cell),
           phases=min(4,w), nonzero_commutators=commutators)


def exposure():
    # Adaptive transcript partition. Use all binary oracle entries and all hidden paths.
    checks=0
    for n in (4,6,8):
        for items in product((0,1),repeat=n):
            for x in range(n):
                def play(missing=-1):
                    used=set()
                    ans=0
                    a=x
                    for t in range(n//2-1):
                        if a//2==missing:
                            return 0
                        used.add(a//2)
                        ans^=items[a]
                        a=(a+1+3*items[a]+t)%n
                    if missing<0:
                        return ans
                    return ans*int(all(j in used for j in range(missing)))
                assert play()==sum(play(k) for k in range(n//2))
                checks+=1
    report(test='adaptive_partition', cases=checks)


if __name__=='__main__':
    scalar_checks()
    for length,t in [(4,2),(5,3),(6,4),(8,3)]:
        native(length,t)
    exposure()

def binary_local():
    for w in (10,18,42,82,2*26**4+2):
        def color(i):
            return 1 if 2<=i%8<=5 else -1
        runs=[]
        for i in range(1,w+1):
            assert color(i)==-color(w+1-i)
            if not runs or runs[-1][0]!=color(i):
                runs.append([color(i),i,i])
            else:
                runs[-1][2]=i
        assert sum(color(i) for i in range(1,w+1))==0
        assert all(end-start<=3 for _,start,end in runs)
        assert all(x[2]+3<y[1] for x,y in zip(runs,runs[2:]))
        report(test='binary_runs', starts=w, lengths=dict(Counter(b-a+1 for _,a,b in runs)))
    for length in (4,5,6,7):
        chain=clockproof.Chain(length)
        unseen=set(range(chain.n))
        sizes=[]
        maxrow=0
        while unseen:
            x=min(unseen)
            sig=clockproof.signature(chain.words[x])
            stack=[x]
            unseen.remove(x)
            component=[]
            while stack:
                y=stack.pop()
                assert clockproof.signature(chain.words[y])==sig
                component.append(y)
                for R in chain.R:
                    maxrow=max(maxrow,len(R[y]))
                    for z in R[y]:
                        if z in unseen:
                            unseen.remove(z)
                            stack.append(z)
            sizes.append(len(component))
        assert maxrow<=3**4 and max(sizes)<=3**7
        report(test='color_component', slots=length, words=chain.n,
               components=len(sizes), largest=max(sizes), maxfiber=maxrow)
    # Condition on how many updates touch a run. Verify a tensor product
    # coefficient of the binomial mixture for every scalar monomial.
    checks=0
    for m in range(1,9):
        for h in range(1,5):
            k=8
            p=Q(h,2*k)
            for x,y in [(Q(0),Q(1)),(Q(1,2),Q(3,5)),(Q(1),Q(0))]:
                lhs=(p*x+(1-p)*y)**m
                rhs=sum(comb(m,j)*p**j*(1-p)**(m-j)*x**j*y**(m-j)
                        for j in range(m+1))
                assert lhs==rhs
                checks+=1
    report(test='conditional_run', identities=checks)


if __name__=='__main__':
    binary_local()
