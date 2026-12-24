"""Exact finite checks of a planted edge, statistical encoding, and centering."""
from collections import Counter
from fractions import Fraction as F
import itertools as it
import math
from check_selector import avg,heat,log,mm
from check_third import tv


def run(k,t,collapse):
    # A finite analogue with independent suffix, alternating two-state redraws and holds.
    states=list(it.product(range(k),range(2)))
    n=len(states)
    eye=heat(tuple(states))
    layers=[heat([((u+j)//2,v) for u,v in states]) for j in (0,1)]
    layers.append(heat([u for u,v in states]))
    mark=[eye]*len(layers)+layers
    K=avg(mark)
    fiber=[(u//2,v) if collapse else (u,0) for u,v in states]
    labels=sorted(set(fiber))
    J=heat(fiber)
    row=J
    for _ in range(t):
        row=mm(row,K)
    W=mm(row,J)
    kernel={}
    for i,a in enumerate(fiber):
        p=tuple(sum(W[i][j] for j,b in enumerate(fiber) if b==y) for y in labels)
        assert sum(p)==1 and (a not in kernel or p==kernel[a])
        kernel[a]=p
    assert all(tv(kernel[fiber[v]],kernel[fiber[2*(k-1)+v]])==1 for v in (0,1))
    pi=Counter()
    for x,y in it.product(range(n),repeat=2):
        if K[x][y]:
            pi[fiber[x],fiber[y]]+=K[x][y]/n
    assert sum(pi.values())==1
    assert all(pi[x,y]==pi[y,x] for x,y in pi)
    path=[0,0]+list(range(1,k))+[k-1,k-1]
    h=len(path)-1
    g={(a,b):tv(kernel[a],kernel[b]) for a,b in pi}
    nu=Counter({z:F(3,4)*p for z,p in pi.items()})
    ratios=[]
    for i,j in zip(path,path[1:]):
        zlaw=Counter()
        event=Counter()
        mat_i=0 if i==j else 3+i%2
        for v in (0,1):
            x,y=states.index((i,v)),states.index((j,v))
            addr=fiber[x],fiber[y]
            zlaw[addr]+=F(1,2)
            event[addr]+=mark[mat_i][x][y]/(n*len(mark))
        prob=sum(event.values())
        assert prob>0
        ratios.append(1/prob)
        assert all(zlaw[z]==event[z]/prob for z in pi)
        for z in pi:
            nu[z]+=F(zlaw[z],4*h)
        # Reconstructing the marked event conditional on records.
        ordinary=sum(pi[z]*event[z]/pi[z]*g[z] for z in pi)
        assert ordinary==prob*sum(zlaw[z]*g[z] for z in pi)
    cap=max(ratios)
    assert sum(nu.values())==1 and all(nu[z]<=cap*pi[z] for z in nu)
    planted=sum(nu[z]*g[z] for z in nu)
    native=sum(pi[z]*g[z] for z in pi)
    assert planted>=F(1,4*h) and native>=planted/cap
    # Worst-case conditional sampler errors measured with respect to pi.
    for i in [0,1]:
        flip=Counter()
        for z in pi:
            flip[z]=F(1,7) if z[0]<z[1] else F(0)
        err=sum(pi[z]*flip[z]*g[z] for z in pi)
        changed=sum(nu[z]*flip[z]*g[z] for z in pi)
        assert changed<=cap*err
        win=F(0)
        for (a,b),p in pi.items():
            f=flip[a,b]
            for r in [0,1]:
                v,w=(a,b) if not r else (b,a)
                for y,(x,x1) in enumerate(zip(kernel[a],kernel[b])):
                    pick=int(kernel[v][y]<kernel[w][y])^r
                    m=(1-f)*(x,x1)[i]+f*(x,x1)[i^1]
                    win+=p*(pick==i)*m/2
        assert win==F(1,2)+native/2-err
    log(case="planted edges",states=n,records=len(labels),steps=t,h=h,
        repeated_steps=3,native=str(native),planted=str(planted),cap=int(cap))


def numbers():
    for a,b in it.product(range(11),repeat=2):
        if a<b:
            continue
        x,y=F(a,10),F(b,10)
        for i in (0,1):
            p=(x,y)[i]
            q=(x+y)/2
            excess=((1-p)*q-p*(1-q))*(-1)**(1+i)/2
            assert excess==(x-y)/4
    log(case="centering",cases=132)
    for n in (16,64,256):
        L=2**int(math.log2(n)**2)
        q=5
        p=n**(2*q+1)
        assert F(p,n**(2*q))==n
        assert p*L>p
        log(case="power check",n=n,q=q,log_cap=L.bit_length()-1,trials=p)


def hide_branch():
    # Orbit law for ordered control or target tags, including an untouched wire.
    for n in range(3,8):
        q=F(1,math.comb(n-1,2))
        orbit=list(it.permutations(range(2,n+1),2))
        perms=list(it.permutations(range(2,n+1)))
        seen=Counter()
        for a,b in orbit:
            if {a,b}=={2,3}:
                continue
            for p in perms:
                seen[p[a-2],p[b-2]]+=1
        assert all(F(seen[y],len(perms))==1-q for y in orbit)
        assert n==3 or q<1
        assert F(1)-q==sum((1-q)/len(perms) for _ in perms)
        log(case="hidden planting",wires=n,permutations=len(perms),survival=str(1-q))


if __name__=="__main__":
    hide_branch()
    for t in (0,1,2,3):
        for c in (0,1):
            run(4*t+6,t,c)
    numbers()
