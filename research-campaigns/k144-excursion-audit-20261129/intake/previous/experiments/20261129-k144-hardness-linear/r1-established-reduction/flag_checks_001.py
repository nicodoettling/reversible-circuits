"""Fano flag, winding, protected-clock and fully decorated shuffle regressions."""
from itertools import product,permutations
import json
import platform
import random
import sys
sys.dont_write_bytecode=True
import flag_bank_001 as flag
import clock_parity_002 as raw
import necklace_001 as neck


def linear(v):
    coeff=0
    for i,(u,w) in enumerate(flag.FLAGS):
        if (v>>i)&1:
            coeff^=sum(((u>>a)&(w>>b)&1)<<(3*a+b) for a in range(3) for b in range(3))
    return coeff


def check_flags():
    out=[]
    for h in range(6):
        for mask,word in flag.stars(h):
            v,p=flag.high((0,flag.IDFRAME),word)
            assert v==mask and p==flag.IDFRAME and mask.bit_count()==3 and not linear(v)
        bs=flag.basis(h)
        got={0}
        for mask,word in bs:
            v,p=flag.high((0,flag.IDFRAME),word)
            assert v==mask and p==flag.IDFRAME and not linear(v) and mask.bit_count()%2==0
            got|={x^mask for x in got}
        assert len(got)==4096
        out.append([14,len(got)])
    return out


def check_winding():
    s=17
    rs=[]
    for mode in (1,2):
        w=flag.winding(s,0,1,2,mode)
        assert not flag.fshadow(w)
        sub=tuple(a for a in w if a//24==0)
        v,p=flag.high((0,flag.IDFRAME),sub)
        expected=1<<(3+2)
        if mode==1:
            assert p!=flag.IDFRAME and linear(v)==0
        else:
            assert p==flag.IDFRAME and linear(v)==expected
        for seed in (299,419,712):
            rng=random.Random(seed)
            pt=tuple(rng.randrange(1,1<<51) for _ in range(6))
            assert flag.prior.apply_point(s,w,pt)==pt
        rs.append([mode,len(w),linear(v),p==flag.IDFRAME])
    return rs


def check_decorated():
    d,r=2,1
    c=raw.Decorated(r,d)
    hs=[a+b+t for a in permutations(range(d)) for b in permutations(range(d))
        for t in product(*[(-1,j) for j in range(d)])]
    ordered=sorted(hs,key=lambda w:(len(neck.necklace(w)),neck.necklace(w),w))
    for j,x in enumerate(ordered):
        assert c.unrank(j)==x
    return [c.total,len(set(map(neck.necklace,hs)))]


def active_bank():
    out=[]
    for seed in (991,1367,4509):
        rng=random.Random(seed)
        b=flag.full_bank(rng.getrandbits)
        assert flag.fshadow(b)==()
        pt=tuple(rng.randrange(1,1<<51) for _ in range(6))
        assert flag.prior.apply_point(17,b,pt)==pt
        zeroes=0
        for h in range(6):
            v,p=flag.high((0,flag.IDFRAME),tuple(a for a in flag.axis.residual(b) if a//24==h))
            assert p==flag.IDFRAME and linear(v)==0 and v.bit_count()%2==0
            zeroes+=int(v==0)
        out.append([len(b),zeroes])
    return out


if __name__=="__main__":
    print(json.dumps({"python":platform.python_version(),"stars":check_flags(),"winding":check_winding(),"decorated":check_decorated(),"bank":active_bank()},sort_keys=True))
