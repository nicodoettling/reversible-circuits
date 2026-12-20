"""Exact projected front move on every length-four word in S3 and S4."""
from collections import Counter
from itertools import permutations,product
from math import factorial
from fractions import Fraction
import json
from board import Board,wire_graph
from check_sampler import literal,diagnostics


def test(n):
    b=Board(n,4)
    T=b.S
    ref=set(literal(n,4,False))
    # For q=0,v=3 one root and two other wires. Either two leaf
    # children with two holds each or one pair child with two holds.
    # All other top outcomes at length four are forced by the two lists.
    pair=('tagged',2,4)
    assert T.menus[pair].choices==(((1,2,2),24),((2,4,2),48))
    names=list(permutations(range(n)))
    times=list(permutations(range(4)))
    hist=Counter()
    joint=Counter()
    # Enumerate lower connected words in the two subtree cases.
    # Cache only literal graph conversions, never rank the output.
    cache={}
    for left in names:
        for clock in times:
            b.set_orders(left,clock)
            fixed=[]
            for key,weight in T.front.choices:
                if key!=(0,3):
                    b.front=T.front.first[key]
                    fixed.append((b.word(),weight))
            labels=sorted(left[1:3])+[left[0]]
            for kind in (0,1):
                for tags in ([(0,1)] if not kind else product(range(2),repeat=2)):
                    low=[None]*4
                    if not kind:
                        for i,j in enumerate(clock):
                            x=labels.index(left[1+i//2])
                            low[j]=(x,x)
                    else:
                        for i,j in enumerate(clock[:2]):
                            x=labels.index(left[1+tags[i]])
                            low[j]=(x,x)
                        for j in clock[2:]:
                            low[j]=(0,1)
                    key=tuple(low)
                    if key not in cache:
                        data=Counter()
                        for bitset in product((0,1),repeat=6-kind):
                            for perm in [(0,1),(1,0)]:
                                data[wire_graph(key,3,bitset,perm)]+=1
                        cache[key]=data
                    # Relative branch mass per configuration is the same:
                    # 1/3 /128 = 2/3 /4 /64.
                    for small,mult in cache[key].items():
                        w=tuple(tuple(sorted((labels[x],labels[y]))) for x,y in small)
                        outcomes=fixed+[(w,24*(1 if n==3 else 4))]
                        assert sum(a for _,a in outcomes)==T.total
                        for z,a in outcomes:
                            hist[z]+=a*mult
                            for y,d in outcomes:
                                joint[z,y]+=a*d*mult
    scale=factorial(n)*factorial(4)*384
    assert hist==Counter({word:scale for word in ref})
    assert all(joint[x,y]==joint[y,x] for x,y in joint)
    assert all(sum(joint[x,y] for y in ref)==scale*T.total for x in ref)
    obs=Counter(v for w in ref for v in diagnostics(n,w))
    print(json.dumps(dict(n=n,m=4,states=len(ref),distinct_transitions=sum(x!=y and c>0
                    for (x,y),c in joint.items()),histogram_bins=len(obs),scale=scale,
                    stationary=True,detailed_balance=True),sort_keys=True))


if __name__=='__main__':
    test(3)
    test(4)
