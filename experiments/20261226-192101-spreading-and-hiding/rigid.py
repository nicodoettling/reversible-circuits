"""A five-letter equality with no four-slot edit on one side at any width."""
import itertools
import json
import sys
from proof_paths import rows,truth,gates,inessential

def multiply(g,p):
    a,b,t=gates[g]
    u=list(p)
    u[t]^=u[a]&u[b]
    return tuple(u)


def solve(x):
    first_two={}
    for pair in itertools.product(range(1,len(gates)),repeat=2):
        first_two.setdefault(truth(pair),[]).append(pair)
    def singleton(four):
        active=len(set.union(*(set(gates[t]) for t in four)))-inessential(four)
        # potential representatives on any width fit on 9 by renaming off support
        if active+(12-active)//2>9:
            return False
        p=truth(four)
        choices=[]
        for a in range(1,len(gates)):
            q=multiply(a,p)
            for b in range(1,len(gates)):
                for tail in first_two.get(multiply(b,q),[]):
                    w=(a,b)+tail
                    if w!=four:
                        return False
                    choices.append(w)
        assert choices==[four]
        return True

    def dep(a,b):
        x,y,z=gates[a]
        u,v,w=gates[b]
        return z in (u,v) or w in (x,y)

    for i,(n,r) in enumerate(rows(x),1):
        if n>5:
            continue
        for j in range(10):
            p=r[:5]
            v=r[5:][::-1]
            r=r[1:]+r[:1]
            if all(dep(a,b) for a,b in itertools.pairwise(p)) and p!=v:
                if singleton(p[:4]) and singleton(p[1:]):
                    assert truth(p)==truth(v)
                    print(json.dumps(dict(id=i,shift=j,width=n,u=[gates[t] for t in p],v=[gates[t] for t in v],check_width=9,
                          doublets=len(first_two),slots=2,nontrivial_first_moves=0)))
                    return
    raise LookupError()
if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    solve(sys.argv[1])
