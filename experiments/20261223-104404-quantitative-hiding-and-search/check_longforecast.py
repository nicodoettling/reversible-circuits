"""Check the refinement and the conditional laws, including ties."""
from collections import defaultdict
from itertools import product
from math import ceil
import json

alphabet = ((0,1,2),(0,1,3),(3,4,5))


def trace(w):
    return tuple(tuple(g for g in w if i in alphabet[g]) for i in range(6))


def edge(record,g,side):
    lists = [list(v) for v in record]
    for i in alphabet[g]:
        assert lists[i].pop(side)==g
    return tuple(tuple(v) for v in lists)


def check(size):
    groups=defaultdict(set)
    small=defaultdict(set)
    for w in product(range(len(alphabet)),repeat=size):
        groups[trace(w)].add(w)
        small[trace(w[1:])].add(w[1:])
    count=0
    for v,words in groups.items():
        for side in (0,-1):
            for g in {w[side] for w in words}:
                rest = {w[1:] if side==0 else w[:-1] for w in words if w[side]==g}
                assert rest == small[edge(v,g,side)]
                count+=1
    print(json.dumps(dict(width=6,size=size,duplicates=3**size-len(groups),
                          disintegrations=count),sort_keys=True))


def layout(n,l,a,h):
    left = [('T',i,min(i+l,a)) for i in range(0,a,l)]
    mid = [('P',a,a+h)] if h else []
    right = [('T',max(a+h,i-l),i) for i in range(n,a+h,-l)]
    return left+mid+right[::-1]


def refine(parts,t):
    out=[]
    for kind,i,j in parts:
        if not i <= t < j:
            out.append((kind,i,j))
            continue
        assert t in (i,j-1)
        if i<t:
            out.append((kind,i,t))
        out.append(('g',t,t+1))
        if t+1<j:
            out.append((kind,t+1,j))
    return out


if __name__=="__main__":
    for length in range(1,9):
        check(length)
    for m in (4,5,8,11,13,20,29,59):
        trials = 0
        for l in range(1,m+2):
            for a in range(m):
                s=layout(m,l,a,0)
                assert refine(s,a)==refine(layout(m,l,a+1,0),a)
                trials+=1
                for h in range(min(4,m-a)):
                    assert refine(layout(m,l,a,h),a+h)==refine(layout(m,l,a,h+1),a+h)
                    trials+=1
                if m-a>=4:
                    assert ('P',a,a+4) in layout(m,l,a,4)
        print(json.dumps(dict(length=m,layouts=trials),sort_keys=True))
