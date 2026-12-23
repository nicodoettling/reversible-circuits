"""Exact small routing and reconstruction checks for a four-slot product field."""
from itertools import product
from collections import defaultdict
from check_prefix import emit
from check_persistent import eval_word, rec

# Extra primitive symbols here denote gates on disjoint fresh triples.
WIRES=[{0,1,2},{3,4,5},{2,5,6},{7,8,9},{6,9,10},{10,11,12}]
support=lambda w: set().union(*(WIRES[x] for x in w))


def route(outer,at,U,V,goal):
    X=outer[:at]+U+outer[at:]
    mark=list(range(at,at+4))
    union=support(U+V)
    special=set()
    changed=True
    while changed:
        prev=len(special)
        for i,a in enumerate(X):
            if i not in mark and union & WIRES[a]:
                special.add(i)
                union |= WIRES[a]
        changed=prev<len(special)
    left=sorted(i for i in special if i<at)
    right=sorted(i for i in special if i>=at+4)
    if len(left)>goal or len(right)>len(X)-goal-4:
        return None
    other=[i for i in range(len(X)) if i not in special and i not in mark]
    p=goal-len(left)
    dest=other[:p]+left+mark+right+other[p:]
    order=list(range(len(X)))
    swaps=[]
    for t,pos in enumerate(dest):
        for j in range(order.index(pos)-1,t-1,-1):
            a,b=order[j:j+2]
            assert WIRES[X[a]].isdisjoint(WIRES[X[b]])
            order[j],order[j+1]=b,a
            swaps.append(j)
    assert order==dest and order[goal:goal+4]==mark
    values=[X[i] for i in order]
    values[goal:goal+4]=V
    for j in reversed(swaps):
        assert WIRES[values[j]].isdisjoint(WIRES[values[j+1]])
        values[j],values[j+1]=values[j+1],values[j]
    assert tuple(values)==outer[:at]+V+outer[at:]
    assert len(swaps)<=len(X)**2
    return tuple(sorted(special)),tuple(swaps)


def routes():
    good=bad=slots=cases=0
    for U,V in (((0,0,1,1),(2,2,2,2)),((0,1,0,2),(1,0,0,2)),
                ((0,0,1,2),(1,2,2,2))):
        assert eval_word(U)==eval_word(V)
        seen={}
        for outer in product(range(6),repeat=4):
            for at in range(5):
                ans=route(outer,at,U,V,2)
                if ans is None:
                    bad+=1
                else:
                    good+=1
                    spec,swaps=ans
                    assert seen.setdefault((at,spec),swaps)==swaps
                    slots+=len(swaps)
        cases+=len(seen)
    assert good and bad and slots
    emit("support components and stable interleaving",valid=good,no_room=bad,
         position_patterns=cases,disjoint_swaps=slots,frame=8,goal=2)


def frames():
    count=0
    for l,q in product((15,18,24,60),(3,4,7)):
        for extra in range(l+4):
            m=(l+4)*q+extra
            for i in range(m-3):
                a=min(q-2,max(1,i//(l+4)))
                lo=(a-1)*(l+4)
                hi=(a+2)*(l+4) if a+2<q else m
                mid=a*(l+4)
                assert lo<=i and i+4<=hi
                assert hi-lo<=5*l and mid-lo>=l and hi-mid-4>=l
                count+=1
    emit("frame size and endpoint margins",positions=count,smallest_length=15,
         number_of_pairs=[3,4,7])


def records():
    # Short field stores its product and long field stores wire lists.
    # Verify both orders are determined by the exterior record.
    checks=0
    for short_first in (True,False):
        table={}
        for short in product(range(3),repeat=3):
            for long in product(range(3),repeat=4):
                key=eval_word(short),rec(long)
                for g,h in ((0,1),(1,0)):
                    if short_first:
                        value=eval_word(short+(g,)),rec((h,)+long)
                    else:
                        value=eval_word((h,)+short),rec(long+(g,))
                    assert table.setdefault((key,g),value)==value
                    checks+=1
    emit("filled records determined by exterior only",cases=checks,
         long_exterior=4,short_exterior=3)


if __name__=="__main__":
    routes()
    frames()
    records()
