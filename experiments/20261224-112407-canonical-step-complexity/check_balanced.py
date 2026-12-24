"""Exact checks for the balanced coupling and rescaling lemma."""
from collections import Counter, defaultdict
from itertools import product
from fractions import Fraction as F
from check_roots import gates, word_product, Heat, emit
from check_matched import split, merge


def choose(z,D0,d):
    eq,neq,end=split(z)
    keep=[]
    chosen=[]
    for a,b in eq:
        if len(chosen)<D0 and a//2<d//2 and a//2 not in chosen:
            keep.append((-1,a//2))
            chosen.append(a//2)
        else:
            keep.append((a,b))
    if len(chosen)<D0:
        return (eq,neq,end),()
    return (tuple(keep),neq,end),tuple(chosen)


def decode(trace,chosen):
    return tuple((trace.count(2*j+1)//2)%2 for j in chosen)


def retained(n,M,D0):
    gs=gates(n)
    d=len(gs)
    classes=defaultdict(list)
    for x in product(range(d),repeat=M):
        key=choose(x,D0,d)
        classes[key].append(x)
    full=words=0
    for (key,chosen),vs in classes.items():
        eq,neq,end=key
        freq=Counter()
        original=word_product(gs,vs[0])
        for z in vs:
            assert word_product(gs,z)==original
            # At any width each occurrence appears once on its target wire.
            targets=[]
            for w in range(n):
                targets.extend(g for g in z if g//(d//n)==w)
            assert decode(z,chosen)==decode(targets,chosen)
            freq[decode(z,chosen)]+=1
        assert len(freq)==2**len(chosen)
        assert len(set(freq.values()))==1
        actual=set()
        for b in product(range(2),repeat=len(chosen)):
            pairs=tuple(p if p[0]>=0 else (2*p[1]+b[chosen.index(p[1])],)*2
                        for p in eq)
            for x in merge((pairs,neq,end)):
                assert x not in actual
                actual.add(x)
        assert actual==set(vs)
        if chosen:
            full+=1
            words+=len(vs)
    emit("unordered names",n=n,M=M,slots=D0,classes=len(classes),
         active_classes=full,active_words=words)


def hh(z,zp,h,l):
    mask=(1<<l)-1
    return sum(((((z>>(j*(l+1)))^(zp>>(j*(l+1))))&1)
                ^(((z&zp)>>(1+j*(l+1))&mask).bit_count()%2))<<j for j in range(h))


def weights(t):
    return F(2)**t/(1+F(2)**t)


def hashes(h,l):
    zlist=range(2**(h*(l+1)))
    for z in zlist:
        row=Counter()
        for v in zlist:
            u=hh(z,v,h,l)
            assert u==hh(v,z,h,l)
            row[u]+=1
        assert len(row)==2**h and len(set(row.values()))==1
        k=(2**h-1)//2
        a=sum(w*weights(s-k if s<=2*k else 0) for s,w in row.items())
        assert a==F(len(zlist),2)
    if h*(l+1)<=6:
        for x,y in product(zlist,repeat=2):
            good=all(((x^y)>>(j*(l+1)+1))&((1<<l)-1) for j in range(h))
            if good:
                pairs=Counter((hh(x,v,h,l),hh(y,v,h,l)) for v in zlist)
                assert len(pairs)==4**h and len(set(pairs.values()))==1
    emit("both directions",h=h,l=l,rows=len(zlist),inputs=len(zlist)**2)


def subset_test():
    h,l=1,3
    n=2**(h*(l+1))
    # Exhaust every nonempty subset of a 16-element row alphabet.
    bitsets=[sum(1<<j for j in range(n) if hh(j,v,h,l)==1) for v in range(n)]
    worst=F(0)
    for W in range(1,1<<n):
        size=W.bit_count()
        good_counts=[(W&b).bit_count() for b in bitsets]
        variance=F(sum((2*k-size)**2 for k in good_counts),n*4*size**2)
        bound=F(h*n,2**(h+l)*size)
        assert variance<=bound
        worst=max(worst,variance/bound)
    emit("all useful row sets",h=h,l=l,subsets=(1<<n)-1,worst_ratio=worst)


def trials(T):
    # Full Toffoli walk at n=3, hence each record identifies a word.
    h=Heat(3,5)
    c=(0,0,1,2,2)
    D=h.power({z:int(z==c) for z in h.words},T)
    base=Counter()
    for x,k in D.items():
        if k:
            for j in range(h.w):
                for y in h.lookup[x,j]:
                    base[x,y]+=F(k,h.den**T*h.w*len(h.lookup[x,j]))
    supp=set(base)|{(y,x) for x,y in base}
    plain=Counter({(x,y):F(D[x],2*h.den**T) for x,y in supp if x==y})
    plain.update({k:v/2 for k,v in base.items()})
    assert sum(plain.values())==1
    avg1,avg0=Counter(),Counter()
    biases=(-12,-4,-1,0,0,1,4,12)
    total=ties=both=changed=0
    for t in biases:
        p=weights(t)
        for x,y in supp:
            b1=p*base[x,y]
            b0=(1-p)*base[y,x]
            if x==y:
                b1+=(1-p)*F(D[x],h.den**T)
                b0+=p*F(D[y],h.den**T)
            avg1[x,y]+=b1/len(biases)
            avg0[y,x]+=b0/len(biases)
            psi=b1/(b1+b0)
            assert b1+b0>=F(1,2**12)*(plain[x,y]+plain[y,x])
            target=F(2)**t*D[x]/(F(2)**t*D[x]+D[y])
            total+=1
            if x==y:
                changed+=psi!=target
                ties+=1
            else:
                assert psi==target
                if b1*b0:
                    both+=1
                    assert F(2)**t*(1-psi)/psi==F(D[y],D[x])
    assert changed>0 and avg1==avg0==plain
    emit("lazy mixture",lag=T,observations=total,ties=ties,
         distinct_two_possible=both,ties_inapplicable=changed)


def calibrate():
    k=0
    for i in range(-1200,1201):
        odds=F(2)**i*F(7,6)
        answer=F(2)**i/(F(2)**i+odds)
        assert F(1,4)<=answer<=F(3,4)
        assert F(2)**i*(1-answer)/answer==odds
        k+=1
    emit("odds rescaled",count=k,smallest=-1200,largest=1200)


if __name__=="__main__":
    for params in ((3,5,1),(3,7,1),(4,4,2)):
        retained(*params)
    for h,l in ((1,2),(2,2),(3,2)):
        hashes(h,l)
    subset_test()
    for t in (0,1,3):
        trials(t)
    calibrate()
