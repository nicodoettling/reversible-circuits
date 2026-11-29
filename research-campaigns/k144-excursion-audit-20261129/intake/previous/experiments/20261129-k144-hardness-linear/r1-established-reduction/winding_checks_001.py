"""Independent native evaluation and linear jet checks of the two-B sweep."""
import json
import platform
import random
import sys
sys.dont_write_bytecode=True
import winding_six_001 as six
import flag_bank_001 as flag
import flag_checks_001 as checks


def direct(s,h,i,j,poly,p):
    mask=(1<<s)-1
    src=p[h]>>(s*j)&mask
    delta=0
    for a in range(poly.bit_length()):
        if (poly>>a)&1:
            k=a%s
            delta^=src if not k else (src>>k)|((src&((1<<k)-1))<<(s-k))
    r=list(p)
    r[h]^=delta<<(i*s)
    return tuple(r)


def general():
    count=0
    for s in (15,16,31):
        for seed in (1710,3302,7169):
            rng=random.Random(seed)
            pt=tuple(rng.randrange(1,1<<(3*s)) for _ in range(6))
            for poly in (0,1,2,3,31,255,1<<s,(1<<s)|1,3<<s|3,rng.getrandbits(2*s)):
                for i,j in ((0,2),(1,0)):
                    w=six.fast_sweep(2,i,j,poly)
                    assert flag.prior.apply_point(s,w,pt)==direct(s,2,i,j,poly,pt)
                    count+=1
    return count


def simultaneous():
    stats=[]
    for s in (15,16,17,31,32,47,64):
        choices=tuple(flag.FLAGS[(7*h+s)%21]+(int(h%3!=1),int(h%3!=0)) for h in range(6))
        w=six.six(s,choices)
        assert len(w)%2==0 and len(w)<=30*s+180 and not flag.fshadow(w)
        for h,(u,v,a,b) in enumerate(choices):
            z,p=flag.high((0,flag.IDFRAME),tuple(x for x in flag.axis.residual(w) if x//24==h))
            wanted=sum(((u>>i)&(v>>j)&1)<<(3*i+j) for i in range(3) for j in range(3))
            assert checks.linear(z)==b*wanted
            assert p[0]==tuple((1<<i)^(u if a and v>>i&1 else 0) for i in range(3))
        for seed in (231,637):
            rng=random.Random(seed)
            pt=tuple(rng.randrange(1,1<<(3*s)) for _ in range(6))
            assert flag.prior.apply_point(s,w,pt)==pt
        stats.append([s,len(w)])
    return stats


if __name__=="__main__":
    print(json.dumps({"python":platform.python_version(),"general_shears":general(),"six_windings":simultaneous()},sort_keys=True))
