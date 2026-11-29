"""Exact right-coset matrix formal-series checks and native physical sections."""
from collections import Counter
from itertools import product
import json
import amalgam_v1 as am
import amalgam_source_v1 as src
import carry_v1 as carry

def run():
    lit=am.lit
    a,b=lit.ID[0,0,1,"I"],lit.ID[0,1,0,"I"]
    x,y,z=lit.ID[0,0,2,"B"],lit.ID[0,1,2,"B"],lit.ID[1,0,1,"B"]
    tags=(a,b,x,y,z)
    g=am.Geometry(15,tags,[am.swap_tag(0,0,1)])
    assert g.size==6 and len(g.trans)==3
    p=(a,b,a)
    assert g.value(p+(x,)+p+(y,))==am.ROOT
    assert g.value((a,x,a,y))!=am.ROOT
    heat=am.Heat(g,4)
    out={}
    for n in (0,2,3,4):
        hist=Counter(g.value(w) for w in product(tags,repeat=n))
        target=tuple(hist) if n<=3 else tuple(hist)[:20]+(am.ROOT,)
        for state in target:
            assert heat.counts(state)[n]==hist[state],(n,state,hist[state],heat.counts(state)[n])
        exp={w for w in product(tags,repeat=n) if g.value(w)==am.ROOT}
        assert {heat.unrank(am.ROOT,n,i) for i in range(len(exp))}==exp
        out[f"length_{n}"]={"distinct":len(hist),"root":len(exp),"targets":len(target)}
    section=src.phase_marker(0,0,1)
    assert len(section)==11
    u=carry.witness(15)
    for p in (u,(1,1,1,1,1,1),(1<<15,1,1,1,1,1)):
        assert am.cos.apply_point(15,section,p)==p
    erased=tuple(a for a in section if a%4!=2)
    assert am.cos.apply_point(15,erased,(1<<15,1,1,1,1,1))[0]!=(1<<15)
    t=2
    R=src.image_rows(t,(0,1,4,2))
    tailmark=(1,4)
    before=src.multiply(R,src.image_rows(t,tailmark[::-1]))
    assert src.multiply(before,src.image_rows(t,tailmark))==R
    out["geometry"]={"J":g.size,"P_cosets":len(g.trans),"ABA_length":11}
    return out


if __name__=="__main__":
    print(json.dumps(run(),sort_keys=True))
