"""Actual bounded fixtures for edge uniqueness, row-cone and multiscale budget."""
from random import Random
import json
import central_tests_v1 as cc

am=cc.am
multi=cc.multi
bank=cc.bank


def sparse_signature(s,w,pts):
    return cc.signature(s,w,tuple(pts))


def run():
    s=17
    k=2
    zset=(0,3,9)
    r=multi.src.rel(2)
    x=(am.lit.ID[2,0,2,"B"],)
    pts=cc.panel(s,k,2)
    values=[sparse_signature(s,bank.bank(k,z)+x,pts) for z in zset]
    assert len(set(values))==len(zset)
    # The selected axis-2 boundary is visited exactly once in oriented raw labels
    # within T on the xP edge. Direct coordinate action separates its three cosets.
    a,b=am.lit.ID[2,0,2,"B"],am.lit.ID[2,0,1,"B"]
    d=am.lit.ID[2,2,1,"I"]
    p=[1]*6
    p[2]=1<<s
    q=p.copy()
    q[2]^=1<<(2*s+16)
    p,q=tuple(p),tuple(q)
    for z in zset:
        w=bank.bank(k,z)
        assert ((am.cos.apply_point(s,w+x,p)[2]^am.cos.apply_point(s,w+x,q)[2])>>15)&1
        assert not (((am.cos.apply_point(s,w,p)[2]^am.cos.apply_point(s,w,q)[2])>>15)&1)
        assert am.cos.apply_point(s,w+r+w[::-1],p)==p
    assert r==(a,d,a,d,b)
    sizes={}
    for n in (256,1024,4096,65536):
        L=multi.bulk_length(n)
        assert L<=2*n and all(cnt>0 for _,cnt in multi.levels(n))
        sizes[n]={"levels":len(multi.levels(n)),"literal_length":L}
    w=multi.bulk(1024,Random(31127).getrandbits)
    assert len(w)==multi.bulk_length(1024)
    assert all(am.cos.apply_point(s,w,u)==u for u in (p,q,*pts))
    return {"sizes":sizes,"protected_masks":len(values),"selected_native_marker":r,
            "example_bulk_length":len(w),"native_point_checks":2+len(pts)}


if __name__=="__main__":
    print(json.dumps(run(),sort_keys=True))
