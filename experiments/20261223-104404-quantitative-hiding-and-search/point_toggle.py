"""Positive-Toffoli realization of the hidden pattern from point.pdf.

Wires 0,1,2 are the selector, source and destination. The pattern wires
are 3,...,k+2 in order. Other wires may start in arbitrary states.
"""
import argparse
import json


def pattern_word(z,padded=True):
    z=tuple(z)
    if any(x not in (0,1) for x in z):
        raise ValueError("use a bit pattern")
    k=len(z)
    L=1<<((8*(k+1)-1).bit_length())
    u,a,b=0,1,2
    factors=[(u,)]+[(i+3,) if bit else (u,i+3) for i,bit in enumerate(z)]
    factors+=[(u,)]*(L-len(factors))
    fresh=iter(range(k+3,k+L+2))
    def balanced(factors,src,dest):
        if len(factors)==1:
            return [(min(x,src),max(x,src),dest) for x in factors[0]]
        j=next(fresh)
        middle=len(factors)//2
        left=balanced(factors[:middle],src,j)
        right=balanced(factors[middle:],j,dest)
        return left+right+left[::-1]+right[::-1]
    result=balanced(factors,a,b)
    if padded:
        room=2*(k+1)**4-len(result)
        if room<0:
            raise ValueError("small k has insufficient prefix budget")
        assert not room%2
        result+=[(0,1,2)]*room
    return tuple(result)


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("pattern")
    p.add_argument("--unpadded",action="store_true")
    args=p.parse_args()
    w=pattern_word(map(int,args.pattern),not args.unpadded)
    print(json.dumps({"length":len(w),"wires":1+max(max(g) for g in w),"word":w}))
