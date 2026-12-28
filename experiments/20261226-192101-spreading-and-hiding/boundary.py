"""Regression for a path temporarily leaving its interchangeable-order record."""
from itertools import product, permutations, combinations
from collections import Counter
import json
from pad import split, key, switch, supports

def check_example():
    x,y,a=3,4,0
    u=(x,)+(a,)*8+(y,)
    v=u[::-1]
    pool=set()
    for i,j in permutations(range(10),2):
        s=[a]*10
        s[i],s[j]=x,y
        t=tuple(s)
        if key(t)==key(u):pool.add(t)
    assert pool=={u,v}
    # Every pair of windows able to cover both changed sites is disjoint.
    # An edit in either would have to preserve that window's product alone.
    pairs=[(i,j) for i in range(7) for j in range(7)
           if all(k in set(range(i,i+4))|set(range(j,j+4)) for k in (0,9))]
    assert pairs==[(0,6),(6,0)]
    def act(w,s):
        for letter in reversed(w):
            p,q,t=sorted(supports[letter])
            if s>>p&1 and s>>q&1:s^=1<<t
        return s
    for i,j in pairs:
        assert i+4<=j or j+4<=i
        assert any(act(u[i:i+4],s)!=act(v[i:i+4],s) for s in range(1<<13))
    assert all(act(u,s)==act(v,s) for s in range(1<<13))
    w=u
    outside=0
    for i in list(range(9))+list(range(7,-1,-1)):
        w=switch(w,i)
        outside+=int(key(w)!=key(u))
    assert w==v and outside
    # Indicator of the one-step neighborhood of u has zero variation at
    # both representatives, while its values at the two are different.
    print(json.dumps(dict(check="two representatives, disjoint one-step neighborhoods",
                          name_count=13,length=10,states=1<<13,window_pairs=pairs,
                          fiber=len(pool),intermediate_outside=outside)))

def check_neighbors():
    a=(0,2,3)
    b=4
    catalog=Counter()
    for w in product(a,repeat=b):
        catalog[key(w)]+=1
    # Uniform three-block records. Sum over the cases with one or two
    # replaced blocks, using disjoint exact sets of changed intervals.
    tests=0
    cells=Counter(catalog.values())
    N=sum(catalog.values())
    for p in product(cells,repeat=3):
        size=p[0]*p[1]*p[2]
        enlarged=0
        for r in range(3):
            for t in combinations(range(3),r):
                value=1
                for j,q in enumerate(p):
                    value*=N-q if j in t else q
                enlarged+=value
        assert enlarged==N**3-(N-p[0])*(N-p[1])*(N-p[2])
        assert enlarged<=size*(3+1)**2*N**2
        tests+=1
    print(json.dumps(dict(check="two-interval enlargement",sizes=cells,
                          blocks=3,block_length=b,words=N**3,cases=tests)))

if __name__=="__main__":
    if not __debug__:raise RuntimeError('Enable assertions')
    check_example()
    check_neighbors()
