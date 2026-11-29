"""Exact closed-surface and local-erasure regressions."""
from collections import Counter,defaultdict
from fractions import Fraction as F
from itertools import combinations, product
import json
from math import comb
import platform
import random

import clock_fiber_v1 as clock
from clock_checks_v1 import eval_half
from core_checks_v1 import ref
import erased_near_v2 as near
import twisted_network_v1 as flux


def faithful_four():
    d = 144
    buckets = defaultdict(list)
    for ab in product(range(d),repeat=2):
        buckets[ref.positive_key(ab)].append(ab)
    words = [u+v[::-1] for pairs in buckets.values() for u in pairs for v in pairs]
    z = len(words)
    assert z == 52740
    rate = F(z, d*d*(1<<((d*d-1).bit_length())))
    inverse = F(d*d,z)
    assert sum(len(pairs)**2 for pairs in buckets.values()) == z
    subsets = [i for k in range(5) for i in combinations(range(4),k)]
    same = {idx:sum(n*n for n in Counter(tuple(w[i] for i in idx) for w in words).values())
            for idx in subsets}
    # c_j counts ordered pairs matching in exactly j positions.
    c = [0]*5
    for j in reversed(range(5)):
        c[j] = sum(cnt for idx,cnt in same.items() if len(idx)==j)
        c[j] -= sum(comb(t,j)*c[t] for t in range(j+1,5))
    assert c[4] == z and sum(c) == z*z and min(c)>=0
    moments = []
    for b in (1,72,143,144):
        alpha=F(d,b)
        beta=F(d*(b-1),b*(d-1))
        second=sum(count*alpha**j*beta**(4-j) for j,count in enumerate(c))/z**2
        assert second >= 1 and (b!=1 or second == F(d**4,z))
        assert b!=144 or second==1
        moments.append([b,str(second)])
    return {"s":15,"m":4,"near_prefixes":d*d,"distinct_two_endpoints":len(buckets),
            "words":z,"rank_gated_success":str(rate),"reverse_acceptance":str(inverse),
            "ordered_word_pair_overlap":c,"relative_second_moments":moments}


def gl2_slices():
    # Two original I shears on axis zero act faithfully on a 2-bit block column.
    a=(1,3); b=(3,2); e=(1,2)
    def app(x,i):
        return (x[0] if i&1 else 0)^(x[1] if i&2 else 0)
    def mul(x,y):
        return tuple(app(x,i) for i in y)
    def val(w):
        x=e
        for t in w:
            x=mul(x,(a,b)[t])
        return x
    members={val(w) for k in range(5) for w in product(range(2),repeat=k)}
    inv={x:next(y for y in members if mul(x,y)==e) for x in members}
    counts=lambda n:Counter(val(w) for w in product(range(2),repeat=n))
    n,l=2,1
    half,face=counts(n),counts(2*(n+l))
    def comm(g,h):
        return mul(mul(g,h),mul(inv[g],inv[h]))
    weights=[sum(n0*n0*face[comm(g,h)] for g,n0 in half.items()) for h in (e,a)]
    assert weights[0]==sum(x*x for x in half.values())*face[e]
    assert 0<weights[1]<weights[0]
    pc=F(weights[0],sum(weights))
    neutral=F(half[e]**2,sum(x*x for x in half.values()))
    charged=F(half[e]**2*face[e],weights[1])
    assert neutral!=charged
    # Independent shared sensor. Real all-neutral detector response set to one.
    gap=pc*(neutral-1)/4
    return {"group":"actual opposite I-shear S3 slice","n":n,"auxiliary_length":6,
            "partition_functions":weights,"neutral_phase_mass":str(pc),
            "neutral_midpoint_id":str(neutral),"charged_midpoint_id":str(charged),
            "calibrated_gap":str(gap)}


def physical():
    s=15
    assert near.k_for(s)==2 and near.k_for(255)==4
    alph=(clock.INDEX[0,0,1,"I"],clock.INDEX[0,1,0,"I"])
    probes = [(1,1,1,1,1,1),(1<<s,1,1,1,1,1)]
    model = {tuple(eval_half(s,w,pt) for pt in probes) for w in product(alph,repeat=2)}
    assert len(model)==3
    rows=[]
    for seed in (18311,27092,66381):
        rng=random.Random(seed)
        for c in range(4):
            x,y,w=flux.row(s,c,rng.getrandbits)
            z=flux.lift(s,(x,y,w),rng.getrandbits)
            assert len(z)==36*s
            point=(1,1<<s,2,1,1,1)
            assert eval_half(s,z,point)==point and eval_half(s,w,point)==point
        word,rep=near.fault_walk(s,2,rng.getrandbits)
        assert len(word)==36*s-2 and len(rep)<=2
        for pt in [(1,2,1,1,1,1),(1<<s,1,1,1,1,1)]:
            assert eval_half(s,word,pt)==eval_half(s,rep,pt)
        # Forced valid correction; all rank bits zero, all-square w case.
        out=near.extract(s,2,lambda:((0,)*(36*s-2),()),lambda width:0)
        assert out==(0,)*(36*s)
        rows.append([seed,len(rep)])
    return {"s":s,"m":36*s,"tested_flux_rows":12,"near_fault_tapes":rows,
            "proper_alphabet_basis_panel_size":len(probes)}


if __name__=="__main__":
    print(json.dumps({"python":platform.python_version(),"reference":faithful_four(),
                      "surface":gl2_slices(),"physical":physical()}, indent=2))
