"""Exhaust restricted literal fibers and coset-phase posteriors at physical s=15."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product
import json
import platform
import sys

sys.dont_write_bytecode=True
from relative_001 import Relative, Decoder
from quotient_001 import prior

I=prior.literal.ID


def reference_state(space,w):
    # reconstruct actual right-coset path geometrically, cancelling only reversals
    chain=[()]
    for k,a in enumerate(w):
        nxt=w[:k+1]
        if space.find(chain[-1][::-1]+nxt) is not None:
            continue
        if len(chain)>=2 and space.find(chain[-2][::-1]+nxt) is not None:
            chain.pop()
        else:
            chain.append(nxt)
    return chain


def run(alphabet,lmax):
    s=15
    space=Relative(s,alphabet)
    dec=Decoder(space)
    panel=space.panel()
    layers=[]
    closed={}
    for n in range(5):
        bins=defaultdict(list)
        for w in product(alphabet,repeat=n):
            q=space.value(w)
            bins[q].append(w)
            assert space.value(space.spelling(q))==q
            assert len(q[0])==len(reference_state(space,w))-1
            if sum(a%4==2 for a in w)<=2 and prior.short.identity(s,w):
                assert q==((),0)
            if n in (2,4):
                g=space.find(w)
                if g is not None:
                    ctx=closed.setdefault(q[0],{})
                    ctx.setdefault((n,g),[]).append(w)
                    kk=space.kernel_state(q[0],panel)
                    assert prior.short.identity(s,space.spelling(kk))
        layers.append(bins)
    allstates=set().union(*layers[:lmax+1])
    for q in allstates:
        for n in range(lmax+1):
            assert dec.count(n,q)==len(layers[n].get(q,()))
        for n in range(lmax+1):
            for rank,w in enumerate(layers[n].get(q,())):
                assert dec.unrank(n,q,rank)==w
    d=len(alphabet)
    base=[]
    for stack,times in closed.items():
        den=sum(Fraction(len(ws),d**n) for (n,g),ws in times.items())
        num=Fraction(len(times.get((2,0),[])),d**2)
        u,v,q=dec.geometry_ratio(stack,2,panel)
        assert Fraction(u,v)==num/den
        base.append((den,num))
    acceptance=sum(x[1] for x in base)/sum(x[0] for x in base)
    assert acceptance>=Fraction(1,2*len(space.reps))
    return {"alphabet":alphabet,"J_order":len(space.reps),"edge_orbits":space.edges,
            "degree":len(space.tops)-1,"panel_size":len(panel),"checked_states":len(allstates),
            "coset_loop_geometries":len(closed),"band_acceptance":str(acceptance),
            "relations_2_B":sum(1 for n in range(5) for w in layers[n][((),0)] if sum(a%4==2 for a in w)<=2)}


if __name__=="__main__":
    alphs=((tuple(sorted((I[0,0,1,"I"],I[0,0,1,"B"],I[1,0,1,"B"]))),3),
           (tuple(sorted((I[0,0,1,"I"],I[0,1,0,"I"],I[0,0,1,"B"],I[0,1,0,"B"]))),2),
           ((I[0,0,1,"I"],),3))
    print(json.dumps({"python":platform.python_version(),"s":15,"slices":[run(a,l) for a,l in alphs]},
                     sort_keys=True))
