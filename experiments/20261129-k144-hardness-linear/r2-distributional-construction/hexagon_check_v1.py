"""Independent dependence-heap checks for the exact single-stack hexagon machine."""
from collections import Counter
from itertools import product
import json
import hexagon_v2 as hh
import currents_v1 as lit


def run():
    out={}
    native=tuple(range(6))
    for n in (0,2,3,4,5,6):
        hist=Counter(hh.canonical(w) for w in product(native,repeat=n))
        for t in ((),(0,),(0,4),(5,2),(0,1,2),(5,0,4)):
            got=hh.coefficient(native,n,t)
            assert got==hist[hh.canonical(t)],(n,t,got,hist[hh.canonical(t)])
        if n<=4:
            for w in product(native,repeat=n):
                assert hh.Machine(tuple((x,) for x in w)).fixed()==(not hh.canonical(w)),w
        out[f"hex_m{n}"]={"words":6**n,"root":hist[()],"distinct":len(hist)}
    a=(0,4)
    for k in (1,2,3,7,16):
        p=(a*k)[:k]
        good=(5,)+p+(5,)+p[::-1]
        bad=(5,)+p+(1,)+(5,)+(1,)+p[::-1]
        for w,wanted in ((good,True),(bad,False)):
            assert hh.Machine(tuple((x,) for x in w)).fixed()==wanted
            assert bool(not hh.canonical(w))==wanted
    assert hh.coefficient(native,0,(1,1))==1
    tags=(lit.ID[0,0,1,"I"],lit.ID[0,0,1,"B"],lit.ID[0,0,2,"B"],
          lit.ID[0,2,1,"B"],lit.ID[1,0,1,"B"])
    sp=hh.Quotient(15,tags)
    f=hh.Fiber(sp,4)
    expected=tuple(w for w in product(tags,repeat=4) if not sp.value(w))
    assert tuple(f.unrank((),4,i) for i in range(f.counts(())[4]))==expected
    out["mixed"]={"length":4,"alphabet":tags,"root":len(expected)}
    out["long_link"]={"largest_length":16,"true_and_false_pairs":5}
    return out


if __name__=="__main__":
    print(json.dumps(run(),sort_keys=True))
