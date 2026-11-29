from itertools import product
from random import Random
import json
import cyclic_field_v1 as cf


def run():
    rng=Random(57105)
    cases=0
    lengths=[]
    for n in (2,4,8):
        f=cf.native_field.Field(n)
        for a,b in ((0,0),(1,1),(f.q-1,2),(3,f.q-1)):
            C=cf.native_field.companion(a,b)
            seq=f.navigate(C)
            assert f.word_left(seq,cf.IDENTITY)==C
            assert cf.coefficients(f,C)==(a,b)
            start=tuple(rng.randrange(6) for _ in range(9))
            conj=f.word_left(start+seq+start[::-1],cf.IDENTITY)
            assert cf.coefficients(f,conj)==(a,b)
            k=cf.isqrt((2*n)//3)
            H=tuple(rng.getrandbits(2*k) for _ in range(k))
            y=rng.getrandbits(k)
            assert cf.decode(n,cf.encode(n,H,y,rng.getrandbits))==(H,y)
            cases+=1
            lengths.append(len(seq))
    for h in range(6):
        w=cf.src.rel(h)
        assert len(w)==5
        assert tuple(x for x in w if x%4!=2)[0]==tuple(x for x in w if x%4!=2)[1]
        for p in ((1,)*6,tuple(1<<15 if i==h else 1 for i in range(6))):
            assert cf.am.cos.apply_point(15,w,p)==p
    # Positive j*=e scale also has a nontrivial eventual branch for a fixed block length.
    e=10
    s=(1<<90)*e*144**e
    n=cf.degree_from_length(s,e)
    assert n and n<=36*s//((1<<60)*e*144**e)<2*n
    return {"companion_cases":cases,"largest_compressed_navigation":max(lengths),
            "tested_fields":[2,4,8],"native_phase_zero_macros":6,"rank_scale":n}


if __name__=="__main__":
    print(json.dumps(run(),sort_keys=True))
