"""Finite audit of the layered sample with many orders. All lists chronological."""
from count import newlayout,letter,options,check_unique
from native import polynomial
from sparse import emit,commute
from math import factorial
from itertools import combinations,permutations
from collections import defaultdict

def layers(width,depth,count):
    f=newlayout()
    Y=[[f() for _ in range(width)] for j in range(8)]
    P=[[f() for _ in range(width+depth+4)] for j in range(8)]
    # Private target names of first and last layer, with the right colors.
    boundaries=[(f(),f()) for _ in range(8)]
    last=f()
    result=[]
    for h in range(count):
        busy=set()
        c=(depth+1)*h
        first=letter(boundaries[c%8][0],last,P[c%8][-1])
        prev=[first[0]]*width
        section=[]
        for j in range(1,depth+1):
            t=(c+j)%8
            targets=Y[t] if j<depth else [boundaries[t][1]]*width
            gates=[]
            for i,z in enumerate(targets):
                old=prev[(i+h+j)%width]
                possible=P[t][:-1]
                pos=(i+2*h+j)%width
                while tuple(sorted((old,possible[pos]))) in busy:pos+=1
                u=letter(z,old,possible[pos])
                gates.append(u);busy.add(u[1:])
            prev=targets
            section.append(tuple(gates))
        last=prev[0]
        result.append((first,section))
    return result,letter(f(),last,f())

def test(w,d,k,brute=False):
    a,end=layers(w,d,k)
    words=[tuple(g for lev in levels for g in lev) for _,levels in a]
    guards=[v for v,_ in a]+[end]
    assert all(len(set(g[1:] for g in u))==w*d for u in words)
    full=tuple(g for r,u in enumerate(words) for g in ((guards[r],)+u))+(end,)
    stats=defaultdict(int)
    # All four-element sublists of individual layers' union, in all orders,
    # including hypothetical orders outside the physical trace. A predecessor
    # list can vary with the order but the number of ordered permutations
    # across all product classes must sum to 24.
    def verify(part):
        saved=set()
        for z in permutations(part):
            if z in saved:continue
            units=options(z)
            assert not saved.intersection(units)
            saved.update(units)
            stats["products"]+=1
        assert len(saved)==24
        stats["subsets"]+=1
    for u in words[:1]:
        for part in combinations(u,4):verify(part)
    # Test every possible near-boundary set, with up to 3 last events of a
    # section and up to 3 first events of the next section.
    for i,x in enumerate(guards):
        before=words[i-1][-3*w:] if i else ()
        after=words[i][:3*w] if i<k else ()
        for t in range(4):
            for left in combinations(before,t):
                for right in combinations(after,3-t):
                    verify(left+(x,)+right)
    for i in range(len(full)-3):
        part=full[i:i+4]
        assert part in options(part)
    if brute:
        u=words[0]
        # All extensions by adjacency. Validate the first and last boundaries
        # on every reached ordering. Each lateral change stays in its section.
        visited={u};todo=[u]
        poly=polynomial(u)
        for word in todo:
            assert polynomial(word)==poly
            ext=(guards[0],)+word+(guards[1],)
            for i in range(len(ext)-3):
                for sub in options(ext[i:i+4]):
                    v=ext[:i]+sub+ext[i+4:]
                    assert v[0]==guards[0] and v[-1]==guards[1]
                    x=v[1:-1]
                    if x not in visited:visited.add(x);todo.append(x)
        assert len(visited)>=factorial(w)**d
        stats["visited"]=len(visited)
        if d<8:assert len(visited)==factorial(w*d)//factorial(d)**w
    emit(width=w,depth=d,sections=k,layer_orders=factorial(w)**d,
         pattern_slots=len(full),**stats)

if __name__=="__main__":
    test(2,3,3,True)
    test(3,3,2,True)
    test(2,8,2,True)
    test(2,11,3)

