"""Direct small input for connectivity at incidence rank three."""
from sparse import *
from extras import whole, mult
from six import alphabet
from itertools import chain
import sys
sys.path.insert(0,"../20261226-192101-spreading-and-hiding")
import island

def test(w,s):
    # Connect output t to i if changing only i can change the correction.
    base=island.start(s)
    rows=[]
    for t,(x,y) in enumerate(zip(base,island.truth(w,s))):
        u=x^y
        if not u:continue
        row=[t]
        for j in range(s):
            k=1<<j
            if ((u^(u>>k)) & ~base[j] & ((1<<(1<<s))-1)):
                row.append(j)
        rows.append(row)
    v=connected(rows) and len(set(chain.from_iterable(rows)))==s
    a=[(t,)+u for t,u in forms(w,s)]
    assert v==(connected(a) and len(set(chain.from_iterable(a)))==s)
    return v

def small(s,m):
    c=Counter()
    for w in product(alphabet(set(range(s))),repeat=m):
        if len(set(chain.from_iterable(w)))<s or not connected(w):continue
        c["words"]+=1
        if reducible(w):
            c["nonreduced"]+=1
            if not test(w,s):c["failed_nonreduced"]+=1
            continue
        if w[0]==w[-1] and m>1:c["repeat"]+=1
        else:c["distinct"]+=1
        assert test(w,s)
        c["connected_correction"]+=1
    assert c["words"]*(2**m)==whole(m,s)*factorial(s)
    emit(test="literal",names=s,length=m,counts=dict(c))

def check(s,m):
    c=Counter()
    first=None
    for w in words(m,3*m-s):
        if not connected(w):continue
        c["mass"]+=mult(w)
        if reducible(w):continue
        c["reduced"]+=1
        if not test(w,s):
            if first is None:first=w
            c["split"]+=1
    assert c["mass"]==whole(m,s)
    r=2*m+1-s
    assert (c["split"]==0)==(r<=3)
    emit(test="by_name",names=s,length=m,rank=r,counts=dict(c),first_failure=first)

if __name__=="__main__":
    for s,m in [(3,2),(4,3),(5,3)]:small(s,m)
    for s,m in [(4,3),(6,4),(5,4)]:check(s,m)
    A,B=(0,1,2),(3,0,4)
    assert not test((A,B,A,B),5)
    assert forms((A,B,A,B),5)==((3,(1,2,4)),)
