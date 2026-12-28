"""Exact finite checks of holds.tex and boundary.tex. Indexing starts at zero."""
from collections import Counter
import itertools as it
import math
from fractions import Fraction as F
from check_endpoint import apply, tables, gate, report


def heatbath():
    # In the three-wire physical group use all three
    # positive Toffolis. Precompute every legal four-window replacement.
    gs=[gate(0,1,2),gate(0,2,1),gate(1,2,0)]
    vals=tables(3)
    by_value={}
    for word in it.product(range(len(gs)),repeat=4):
        t=apply([gs[j] for j in word],vals)
        by_value.setdefault(t,[]).append(word)
    classes={a:c for c in by_value.values() for a in c}
    def execute(x,attempt):
        if attempt is None:
            return x,F(1,2)
        i,j=attempt
        choices=classes[x[i:i+4]]
        y=choices[j%len(choices)]
        return x[:i]+y+x[i+4:],F(1,2*(len(x)-3)*len(choices))
    return execute,classes


def check_reorder():
    step,classes=heatbath()
    def trace(word,s):
        hist=[word]
        prob=F(1)
        for t in s:
            word,p=step(word,t)
            hist.append(word)
            prob*=p
        return hist,prob
    L=2
    word=(0,1,2,0,1,0,0,1,1,2,1,0,2)
    w=len(word)-3
    # Include the two ends of the word and a chain of overlapping starts.
    choices=[None]+[(i,(i*2+1)%7) for i in [0,2,4,5,7,9]]
    counted=Counter()
    pre=Counter()
    total=0
    for mark in range(w):
        for s in it.product(choices,repeat=2*L):
            if None not in s:
                continue
            left=mark
            right=mark+3
            safe=[]
            blocked=[]
            for a in s:
                if a is None or a[0]>right or a[0]+3<left:
                    safe.append(a)
                else:
                    blocked.append(a)
                    left=min(left,a[0])
                    right=max(right,a[0]+3)
            safe.remove(None)
            if len(safe)<L:
                continue
            common=[]
            for label in [0,1]:
                j=(mark,2)
                orig,prob=trace(word,([j] if label else [])+list(s))
                actual_prob=prob*(2*w if label else 1)
                new=safe+[(j if label else None)]+blocked
                alt,nprob=trace(word,new)
                assert alt[-1]==orig[-1]
                assert actual_prob==nprob*(w if label else 1)
                common.append(alt[:L+1])
                pre[mark,label,tuple(new),len(blocked)]+=1
                counted[label,len(blocked)]+=1
                total+=1
            assert common[0]==common[1]
    assert all(v<=(2*L+1)**(key[-1]+2) for key,v in pre.items())
    report("early schedule reordering and weights", width=3, slots=len(word),
           examined=w*len(choices)**(2*L), transformed=total,
           class_sizes=sorted(set(map(len,classes.values()))),
           postponed_by_label=sorted((i,j,t) for (i,j),t in counted.items()),
           maximum_preimages_per_size=max(pre.values()))


def toy_forcing():
    # Nonlazy update of a uniformly chosen one of two binary coordinates.
    # Action rank 0 means self, 1 means toggle. The reader chooses an index
    # based on the displayed terminal, then the site seen on the first read.
    T=6
    m=3
    k=2
    transitions=[None,0,1,2,3]
    def run(x,t):
        return x if t is None else x^((t%2)<<(t//2))
    def terms(length,active):
        out=Counter()
        for seq in it.product((transitions[1:] if active else transitions),repeat=length):
            x=0
            h=seq.count(None)
            for t in seq:
                x=run(x,t)
            out[x]+=F(1,(2**h)*(4 if active else 8)**(length-h))
        return out
    lh=terms(T-k,False)
    ah=terms(m-k,True)
    obs=Counter()
    active=Counter()
    for seq in it.product(transitions,repeat=T):
        x=0
        for t in seq:
            x=run(x,t)
        count=seq.count(None)
        p=F(1,2**count*8**(T-count))
        i=x%T
        j=(i+1+x)%T
        if seq[i] is None and seq[j] is None:
            obs[x]+=p
        a=[s for s in seq if s is not None]
        if len(a)==m:
            i=x%m
            z=a[i]//2
            j=(i+1+z)%m
            if a[i]%2==0 and a[j]%2==0:
                active[x,z,a[j]//2]+=p
    for x in range(4):
        assert obs[x]==lh[x]/2**k
        for i,j in it.product(range(2),repeat=2):
            assert active[x,i,j]==F(math.comb(T,m),2**T)*ah[x]/4**k
    report("adaptive holds and self-first choices", examined=5**T,
           T=T,active_count=m,probes=k,hold_cells=len(obs),active_cells=len(active))


def binomial():
    # At small T use a larger self coefficient to avoid enormous constants.
    for T in (128,512,1024):
        k=2
        u=1
        radius=math.isqrt(T*u)
        for a,b in [(F(1,2),F(1,2)),(F(3,8),F(3,4))]:
            r=T if a==b else T//2
            def prob(n,p,i):
                return F(0) if not 0<=i<=n else math.comb(n,i)*p**i*(1-p)**(n-i)
            ratios=[]
            for i in range(math.ceil(T*a)-radius, math.floor(T*a)+radius+1):
                for j in (0,1):
                    ratios.append(prob(T,a,i)/prob(r-k,b,i+j))
            report("central binomial comparison", T=T,k=k,
                   numerator=str(a), denominator=str(b), terms=len(ratios),
                   max_ratio_rounded=format(float(max(ratios)),".8g"))


if __name__=="__main__":
    check_reorder()
    toy_forcing()
    binomial()
