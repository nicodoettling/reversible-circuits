"""Finite exact inclusion moments, polynomial high rows, and winding controls."""
from collections import Counter
from fractions import Fraction
from itertools import permutations
import json
import platform
import random
import sys
sys.dont_write_bytecode=True
import flag_bank_001 as flag
import winding_six_001 as six

E=(0,1,2)
S=((1,0,2),(2,1,0),(0,2,1))
J={E,S[0]}
d=144
A=Counter({S[0]:108+12,S[1]:12,S[2]:12})
B=Counter({S[1]:6})


def distributions(n,mask):
    data={E:1}
    for i in range(n):
        nxt=Counter()
        for a,v in data.items():
            for b,w in (B if mask>>i&1 else A).items():
                nxt[tuple(a[k] for k in b)]+=v*w
        data=nxt
    return data


def inclusion():
    counts=[]
    for n in (2,4,6,8):
        base=distributions(n,0)
        p=Fraction(base[E],d**n)
        assert p>=Fraction(11700**(n//2),2*d**n)
        tests=0
        for mask in range(1<<n):
            restricted=distributions(n,mask)
            k=mask.bit_count()
            for allowed in ((E,),tuple(J)):
                lhs=Fraction(sum(restricted.get(g,0) for g in allowed),sum(base.get(g,0) for g in allowed))
                rhs=len(allowed)**n*Fraction(6,d)**(k*n)
                assert lhs**n*p**k<=rhs
                tests+=1
        counts.append([n,tests,str(p)])
    assert (216*16001*1000)**2 < 1999**2*16000**2*11700
    return counts


def generic(w,h):
    data=[[int(i==j) for j in range(3)] for i in range(3)]
    for a in reversed(w):
        hh,i,j,c=flag.prior.literal.SYMBOLS[a]
        if hh==h and c in ("B","I"):
            sh=int(c=="B")
            data[i]=[x^(y<<sh) for x,y in zip(data[i],data[j])]
    return tuple(tuple(row) for row in data)


def physical():
    ret=[]
    eye=generic((),0)
    for s in (23,31,47):
        for seed in (2601,6071):
            rng=random.Random(seed)
            h=0
            # Every half has <s-15 B0, while the complete word can exceed that.
            short=[]
            for _ in range(s-19):
                short.append(flag.kernel.INDEX[h,0,1,"B"])
                short.append(flag.kernel.INDEX[h,1,0,"I"])
                if rng.getrandbits(1):
                    short.append(flag.kernel.INDEX[1,0,2,"G"])
            short=tuple(short)
            true=short+flag.kernel.menu_b(h,0,2)+short[::-1]
            phase=(flag.kernel.INDEX[h,1,0,"I"],flag.kernel.INDEX[1,0,2,"G"])
            w=true+phase
            for z in (w,flag.axis.residual(w)):
                for j in range(6):
                    assert generic(z,j)==generic(phase,j)
            wind=six.six(s,tuple((1,2,1,1) if j==h else (1,2,0,0) for j in range(6)))
            assert generic(wind,h)!=eye
            ret.append([s,seed,sum(a//24==h and a%4==2 for a in w),sum(a//24==h and a%4==2 for a in wind)])
    return ret


if __name__=="__main__":
    print(json.dumps({"python":platform.python_version(),"moments":inclusion(),"physical":physical()},sort_keys=True))
