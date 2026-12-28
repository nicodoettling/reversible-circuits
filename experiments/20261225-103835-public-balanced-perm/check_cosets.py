"""Finite action laws and dimension counts. Standard library only."""
import json
from itertools import product, permutations
from collections import Counter
from fractions import Fraction as F


def row(test,**fields):
    print(json.dumps(dict(test=test,**fields),sort_keys=True))


def check_vectors():
    for s,k in ((2,1),(3,1),(3,2),(4,2),(5,2),(6,3)):
        d=s-k
        shifts=range(2**k)
        checked=0
        for offset in product(shifts,repeat=d):
            for high in (0,1):
                cols=[u^(high<<(k+i)) for i,u in enumerate(offset)]
                image=Counter()
                for x in range(1<<d):
                    q=0
                    for i,v in enumerate(cols):
                        if (x>>i)&1:
                            q^=v
                    for u in shifts:
                        image[u^q]+=1
                assert len(image)==1<<(s if high else k)
                assert set(image.values())=={1 if high else 1<<d}
                checked+=1
        row("named_subspace",s=s,k=k,matrices=checked)


def check_group():
    # The free action is checked exhaustively on small random-name tables
    # (all tables, in fact, once the ordered references are fixed).
    for n in (2,3):
        q=1<<(n-1)
        keys=[i for i in range(2*q) if i not in (0,q)]
        tot=0
        for names in permutations(keys):
            f=list(range(2*q))
            for i,y in zip(keys,names):
                f[i]=y
            J=lambda x,g:f[f.index(x)^g]
            for x in f:
                assert len({J(x,g) for g in range(q)})==q
                for a,b in product(range(q),repeat=2):
                    assert J(J(x,a),b)==J(x,a^b)
                assert {J(0,g) for g in range(q)}.isdisjoint({J(q,g) for g in range(q)})
            tot+=1
        row("free_action",n=n,encodings=tot,orbit_size=q)


def check_columns():
    for d in (1,2,3,4):
        count=0
        for values in product(range(5), repeat=d+1):
            if values[-1]<=values[0]: continue
            drift=[F(b-a,4) for a,b in zip(values,values[1:])]
            e=F(values[-1]-values[0],8)
            best=max(drift)
            assert best>=2*e/d and best/4>=e/(2*d)
            count+=1
        row("column_gap",directions=d,acceptance_vectors=count)


if __name__=="__main__":
    check_vectors()
    check_group()
    check_columns()
