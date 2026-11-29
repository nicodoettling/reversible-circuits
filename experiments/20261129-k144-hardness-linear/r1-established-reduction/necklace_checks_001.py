"""Exact checks of weighted nonstationary cyclic classes and the extension field."""
from collections import Counter
from itertools import product
import json
import platform
import random
import sys
sys.dont_write_bytecode=True
import field_section_001 as field
import necklace_001 as enc
import multi_side_001 as sides


def cyclic_fixture(cells,size):
    chart=enc.Chart(cells,size)
    brute=Counter()
    orders={}
    for h in product(*(range(len(cell)) for cell in cells)):
        seq=tuple(a for cell,i in zip(cells,h) for a in cell[i])
        name=enc.necklace(seq)
        brute[name]+=1
        orders.setdefault(name,[]).append(h)
    for k in range(chart.degree+1):
        for t in range(size**k+1):
            if k>=4 and t not in (0,1,size**k) and t%9:
                continue
            want=sum(n for w,n in brute.items() if len(w)==k and sum(a*size**j for j,a in enumerate(reversed(w)))>=t)
            assert chart.count_ge(k,t)==want,(k,t,chart.count_ge(k,t),want)
    ranked=[(w,h) for w in sorted(brute,key=lambda w:(len(w),w)) for h in orders[w]]
    for i,(w,hist) in enumerate(ranked):
        assert chart.unrank(i)==hist
        lo,hi=chart.interval(w)
        assert lo<=i<hi and hi-lo==brute[w]
    return {"histories":len(ranked),"classes":len(brute),"largest":max(brute.values()),"dur":chart.degree}


def field_fixtures():
    eye=((1,0,0),(0,1,0),(0,0,1))
    rows=[]
    for n in (2,4):
        f=field.Field(n)
        targets=list(product(range(f.q),repeat=2)) if n==2 else [(0,0),(1,1),(13,5)]
        for a,b in targets:
            dest=field.companion(a,b)
            w=field.program(n,0,dest,(),37,(4,1,5,0))
            assert f.word_left(w,eye)==dest
            parity=0
            for mark in w:
                parity^=1<<mark
            assert parity==37
            rows.append(len(w))
    return rows


def physical():
    cases=[]
    for seed in (11991,30217,65231):
        rng=random.Random(seed)
        r=1+rng.randrange(3)
        gs=[sides.drive(h,h+1,r) for h in (0,2,4)]
        a,b,c=gs
        w=sides.coat(a+b+c+a[::-1]+c[::-1]+b[::-1],17,rng.getrandbits)
        p=tuple(rng.randrange(1,1<<51) for _ in range(6))
        assert sides.prior.apply_point(17,w,p)==p
        ix=tuple(x//24 for x in w if x%4==2)
        z=tuple(z for h in (0,2,4) for z in (h,h+1)*r)
        # One positive side and inverse order acb in the last three pieces.
        fwd=[(h,h+1)*r for h in (0,2,4)]
        expected=z+fwd[0][::-1]+fwd[2][::-1]+fwd[1][::-1]
        assert enc.normal(ix)==expected
        cases.append([seed,r,len(w),len(enc.necklace(ix))])
    return cases


if __name__=="__main__":
    first=tuple(tuple((a,) for a in (0,1,2)) for _ in range(4))
    second=(((0,-1),(-1,2)),((1,1),(2,0),(-1,-1)),((2,1),(0,0)))
    third=(((2,2),(-1,-1)),((0,),(0,),(1,)),((2,),(1,)))
    print(json.dumps({"python":platform.python_version(),"necklace":[cyclic_fixture(f,3) for f in (first,second,third)],"field_lengths":field_fixtures(),"physical":physical()},sort_keys=True))
