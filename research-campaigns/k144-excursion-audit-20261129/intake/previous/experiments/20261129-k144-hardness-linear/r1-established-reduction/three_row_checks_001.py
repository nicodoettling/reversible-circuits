"""Finite exact row-kernel certificates and protected mixed semantic checks."""
from itertools import product
import json
import platform
import random
import sys
sys.dont_write_bytecode=True
import three_row_001 as mod


def pmul(x,y):
    ans=0
    while y:
        if y&1:
            ans^=x
        x<<=1
        y>>=1
    return ans


def independent(rows,r):
    for coeff in product(range(1<<(r+1)),repeat=3):
        if not any(coeff):
            continue
        if all((pmul(coeff[0],rows[0][j])^pmul(coeff[1],rows[1][j])^pmul(coeff[2],rows[2][j])) < (1<<(r+1)) for j in range(3)):
            return True
    return False


def run():
    out=[]
    for d in (2,3,4,7,13):
        z=mod.side(0,d)
        mat=mod.formal(z,0)
        y=1<<d
        assert mat==((1^(1<<(3*d)),y,1<<(2*d)),(1<<(2*d),1,y),(y,0,1))
        assert not mod.has_low_row(mat,d-1)
        assert mod.has_low_row(mat,d)
        if d<=4:
            assert independent(mat,d-1)==mod.has_low_row(mat,d-1)
        b=(mod.kernel.INDEX[3,0,1,"B"],)
        w=sum((mod.shield(p) for p in (z,b,z[::-1],b)),())
        sortedw=mod.flag.axis.residual(w)
        assert not mod.flag.fshadow(w)
        for seed in (601,2207):
            rng=random.Random(seed)
            p=tuple(rng.randrange(1,1<<93) for _ in range(6))
            assert mod.flag.prior.apply_point(31,sortedw,p)==p
        out.append([d,len(z),len(sortedw)])
    return out


if __name__=="__main__":
    print(json.dumps({"python":platform.python_version(),"three_row":run()}))
