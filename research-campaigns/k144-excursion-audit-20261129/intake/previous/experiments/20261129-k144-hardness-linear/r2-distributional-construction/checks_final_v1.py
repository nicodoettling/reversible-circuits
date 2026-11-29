"""Focused finite checks of rotated and hybrid source maps, deletion norm and wide guard."""
from itertools import combinations,product
from random import Random
import json
import rotated_v1 as rr
import hybrid_source_v2 as hy
import wide_source_v1 as wd
import carry_bank_v1 as bk
import dense_banks_v1 as dd


def free(w):
    st=[]
    for a in w:
        if st and st[-1]==a: st.pop()
        else: st.append(a)
    return tuple(st)


def deletion(w):
    for k in range(len(w)+1):
        for ix in combinations(range(len(w)),k):
            if not free(tuple(a for i,a in enumerate(w) if i not in ix)):
                return k


def witness(s,k,h,t,b):
    p=list((1,)*6)
    u=bk.point(s,k,b)
    p[h]=1<<s
    p[t]=u[5]
    sig=rr.signs(h)
    if sig[t]==-1:
        v=next(v for v in range(6) if v not in (h,t))
        p[v]=2 if sig[v]<0 else 1<<(s+1)
    return tuple(p)


def run():
    s=15
    ran=Random(390041)
    out={}
    for h,t in ((0,5),(0,1),(3,0),(2,4),(4,2)):
        k,z=2,11
        w,states=rr.trace_bank(k,h,t,z)
        points=tuple(witness(s,k,h,t,b) for b in range(4))
        for p in points:
            for cut in sorted(set((0,3,19,86,116,209,len(w)-7,len(w)))):
                assert rr.c.apply_point(s,w[:cut],p)==rr.apply_state(s,k,states[cut],p),(h,t,cut,p)
            assert rr.c.apply_point(s,w,p)==rr.table_point(s,k,h,t,z,p)
        out[f"rotate_{h}_{t}"]={"length":len(w),"point_cuts":len(points)*8,
                                "moved":sum(rr.table_point(s,k,h,t,z,p)!=p for p in points)}
    n,k,s=1,0,48
    (w,states),mid=hy.trace(s,n,k,1,1,ran.getrandbits)
    for p in (bk.point(s,k,0),(1,1,1,1,1,1)):
        for cut in (0,91,232,mid-1,mid,mid+1,len(w)-3,len(w)):
            ops,z,tail=states[cut]
            got=dd.apply_ops(s,ops,hy.sparse.single_point(s,k,z,rr.c.apply_point(s,tail,p)))
            assert got==rr.c.apply_point(s,w[:cut],p),(cut,p)
    for length in range(7):
        for w0 in product(range(3),repeat=length):
            assert wd.reflected_length(w0)==deletion(w0)
            assert wd.reflected_length((2,)+w0+(2,))==wd.reflected_length(w0)
    for mask in range(4):
        prefix=wd.guard(1,mask)
        assert all(rr.c.apply_point(15,prefix,bk.point(15,1,i))==bk.point(15,1,i) for i in range(2))
    out["hybrid"]={"length":len(w),"middle":mid,"point_cuts":16}
    out["reflection"]={"max_length":6,"alphabet":3,"cases":sum(3**j for j in range(7))}
    out["wide"]={"r":2,"masks":4}
    return out


if __name__=="__main__":
    print(json.dumps(run(),sort_keys=True))
