"""Bounded exact checks for charge/Euler strip counting."""
from collections import defaultdict
from itertools import product
import json
import platform
import random

from clock_checks_v1 import eval_half
import lamp_strip_v1 as lamp
from strip_euler_v1 import Arc, StripRanks


def synthetic():
    # Directed multitypes incl. loops, parallel labels and mixed masks.
    arcs=[(Arc(0,1,((0,),(1,))),Arc(1,2,((2,),))),
          (Arc(0,3,((3,),)),Arc(2,1,((4,),)),Arc(1,0,((5,),))),
          (Arc(1,4,((6,),)),Arc(2,4,((7,),)))]
    checked=0
    words=0
    for start in (0,1):
        live=[(start,0,())]
        for t in range(5):
            grouped=defaultdict(set)
            for q,c,w in live:
                grouped[q,c].add(w)
            for end in range(3):
                for c in range(8):
                    ranks=StripRanks(arcs,t,start=start,end=end,charge=c)
                    truth=grouped[end,c]
                    assert ranks.count==len(truth)
                    assert {ranks.unrank(i) for i in range(ranks.count)}==truth
                    checked+=1
                    words+=len(truth)
            live=[(a.target,c^a.mask,w+lab) for q,c,w in live for a in arcs[q] for lab in a.labels]
    return {"target_cases":checked,"ranks":words}


def charges():
    rows=[]
    for s in (15,32,70,136):
        r=s//32
        for p in range(r+1):
            test=lamp.ChargeTest(s,r,p)
            for q in range(max(0,p-1),min(r,p+1)+1):
                for bit in range(2):
                    w=lamp.shift_clock(q-p)+(lamp.LAMP if bit else ())
                    # The matcher assembles the equivalent relative word on an
                    # all-one probe; check its algebraic code directly, avoiding
                    # a full C1 comparison of long equivalent spellings.
                    pure=w+lamp.shift_clock(p-q)
                    out=lamp.finite.c.apply_point(s,pure,test.probe)
                    mask=lamp.decompose(test.columns,out[0]>>s)
                    assert mask==(bit<<q) and out[1:]==test.probe[1:]
            assert test.transition((),p)==0
        rows.append([s,r])
    return rows


def matched():
    # Two observable I roots, r=0, length-two blocks. Only equality-doubles
    # enter H, since the proper GL2 action lacks any mixed h/t lamp.
    s=15
    alph=(lamp.clock.INDEX[0,0,1,"I"],lamp.clock.INDEX[0,1,0,"I"])
    table=lamp.full_transitions(s,0,2,alph)
    assert len(table[0])==1 and set(table[0][0].labels)=={(a,a) for a in alph}
    ranks=StripRanks(table,3)
    assert ranks.count==8
    return {"s":s,"length":6,"words":ranks.count,"alphabet":alph}


def physical():
    rows=[]
    for s in (15,32):
        r=s//32
        arcs=lamp.certified_transitions(r)
        ranks=StripRanks(arcs,(36*s)//120)
        for seed in (34219,60728,81400):
            rng=random.Random(seed)
            w=lamp.sample(s,rng.getrandbits)
            assert len(w)==36*s and ranks.count>0
            for pt in [(1,1<<s,1,1,1,1),(1^(1<<(s+1)),3,1,1,1,1)]:
                assert eval_half(s,w,pt)==pt
        rows.append([s,r,(36*s)%120,str(ranks.count)])
    return rows


if __name__=="__main__":
    print(json.dumps({"python":platform.python_version(),"synthetic":synthetic(),
                      "actual_charges":charges(),"matched_slice":matched(),
                      "physical":physical()},indent=2))
