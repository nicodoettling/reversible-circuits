"""Exact finite checks for the certified range problem. No security experiment."""
import itertools as it
import math
from collections import Counter
from fractions import Fraction as Fr
from check_selector import log
from check_converse import maps


def toy_code():
    # Degree < 3 binary coefficient polynomials over GF(4).
    def times(a,b):
        x=(a if b&1 else 0)^((a<<1) if b&2 else 0)
        return x^(7 if x&4 else 0)
    def val(v,u):
        y=0
        for i in [2,1,0]:
            y=times(y,u)^((v>>i)&1)
        return y
    def sign(v,a,b):
        return (-1)**((val(v,a)&b).bit_count())
    count=0
    for v,w in it.combinations(range(8),2):
        agree=sum(val(v,a)==val(w,a) for a in range(4))
        corr=sum(sign(v,a,b)*sign(w,a,b) for a,b in it.product(range(4),repeat=2))
        assert corr==4*agree<=8
        count+=1
    sets=[{4*i+(times(a,i)^b) for i in range(4)}
          for a,b in it.product(range(4),repeat=2)]
    assert max(len(S&T) for S,T in it.combinations(sets,2))==1
    for i,S in enumerate(sets[:4]+sets[4:6]):
        outer=0xa413
        for T in sets[:4]+sets[4:6]:
            if S==T:
                continue
            table={}
            for seed in range(16):
                bits=outer
                for j,k in enumerate(sorted(S)):
                    bits=(bits&~(1<<k))|(((seed>>j)&1)<<k)
                cut=bits&sum(1<<k for k in S&T)
                free=sum(((bits>>k)&1)<<j for j,k in enumerate(sorted(T)))
                assert table.setdefault(cut,free)==free
            assert len(table)<=2
    log(case="graph sets and code correlation",polynomial_pairs=count,sets=len(sets))


def leakage():
    # Joint variation is invariant under every mask on the disclosed bits.
    # An independent uniform reference uses exactly their true marginal.
    cases=0
    for m in ([0,1,2,3], [0,1,4,7], [0,0,1,1], [1,1,1,1]):
        for h in maps(3,1):
            ref=None
            for mask in it.product(range(2),repeat=4):
                adj=Counter()
                for v,s in it.product(m,range(2)):
                    y=(v^(v>>1)^((v>>2)&s))&1
                    extra=2*h[v]+s
                    adj[extra, y^mask[extra]]+=1
                dev=sum(abs(adj[e,0]-adj[e,1]) for e in range(4))
                err=Fr(dev,2*sum(adj.values()))
                if ref is None:
                    ref=err
                assert err==ref
                cases+=1
    log(case="arbitrary masks and side information",checks=cases)


def proof():
    # Reserved outputs 0,1 and fallback 2. A single exceptional success is enough.
    n=0
    for side in range(2):
        for raw in it.product(range(4),repeat=2):
            for target in it.product(range(2),repeat=2):
                def out(e,x,w):
                    if e:
                        return raw[x] if raw[x]>=2 else 2
                    return side if target[w] else 2
                values=[out(*args) for args in it.product(range(4),range(2),range(2))]
                assert (side in values)==bool(any(target))
                assert 1-side not in values
                assert Fr(values.count(side),len(values))<=Fr(1,4)
                n+=1
    # Controlled addition and restoring intermediate register, including dirty bits.
    for a,b,i,j,h in it.product(range(2),repeat=5):
        jj,hh=j,h
        for _ in range(2):
            hh^=jj*b
            jj^=i*a
        assert (jj,hh)==(j,h^(i*a*b))
    log(case="reserved outputs and controlled additions",programs=n,assignments=32)


def small_map():
    cases=0
    collisions=0
    for image in [(1,), (1,1), (0,3,7,3), (0,1,2,3)]:
        hs=list(maps(3,3))
        bad=0
        for h in hs:
            if len({h[x] for x in image})<len(set(image)):
                bad+=1
                continue
            groups={}
            for x,s in it.product(image,range(4)):
                z=(h[x],s)
                groups.setdefault(z,set()).add((x,s))
            assert all(len(v)==1 for v in groups.values())
            assert len(groups)==len(set(image))*4
            cases+=1
        assert Fr(bad,len(hs))<=Fr(math.comb(len(set(image)),2),8)
        collisions+=bad
    log(case="short hash on small images",good=cases,collisions=collisions)


def powers():
    # gamma=1/4, alpha=1/16, K=3, b=96, A=97, h=50.
    for k in (8,12,24,40):
        p=1<<k
        t=p**48
        l=p**96
        m=p**97
        h=50
        u=1<<((8*(p+(m*t+1).bit_length())-1).bit_length())
        Q=2*u
        q=Q*Q
        assert m.bit_length()+2*(p+48*k)+2<=u
        assert Q**(h+1)>=t and Q>h
        assert 4*p+(t-1)*2**h+1+3*(p+48*k)<l
        assert p+q<p**4//2
        log(case="powers",log_index=k,log_width=16*k,seed=q)


if __name__=="__main__":
    toy_code()
    leakage()
    proof()
    small_map()
    powers()
