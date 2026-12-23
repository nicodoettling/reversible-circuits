"""Small exact checks for records, ranks and within-group transpositions."""
from check_prefix import emit
from check_trace import SUPPORTS, record, move
from itertools import permutations, product, combinations
from collections import defaultdict
from math import factorial, prod, log


def code(x,reserve,cutoff):
    groups = []
    m=len(x)
    def visit(lo,hi,available):
        if not available:
            return
        selected = tuple(i for i in available
                         if all(i==j or SUPPORTS[x[i]].isdisjoint(SUPPORTS[x[j]])
                                for j in range(lo,hi)))
        if selected:
            if len(selected)*cutoff>=hi-lo:
                groups.append(selected)
            else:
                groups.extend((i,) for i in selected)
        remain = [i for i in available if i not in selected]
        if remain:
            mid=(lo+hi)//2
            assert lo<mid<hi
            visit(lo,mid,[i for i in remain if i<mid])
            visit(mid,hi,[i for i in remain if i>=mid])
    start=0
    if reserve and m>=2:
        if SUPPORTS[x[0]].isdisjoint(SUPPORTS[x[1]]):
            groups.append((0,1))
        else:
            groups.extend([(0,),(1,)])
        start=2
    visit(start,m,list(range(start,m)))
    return tuple((ids,tuple(sorted(x[i] for i in ids))) for ids in groups)


def reconstruct(c):
    m=sum(len(indices) for indices,gates in c)
    assert sorted(i for inds,gates in c for i in inds)==list(range(m))
    res=[]
    # Groups are ordered least significant first.
    for index in range(prod(factorial(len(g)) for _,g in c)):
        output=[None]*m
        t=index
        recovered=0
        base=1
        for indices,g in c:
            r=factorial(len(g))
            t,s=divmod(t,r)
            for i,v in zip(indices,list(permutations(g))[s]):
                output[i]=v
            recovered += base*list(permutations(g)).index(tuple(output[i] for i in indices))
            base*=r
        assert recovered==index and t==0
        res.append(tuple(output))
    return res


def fibers():
    seen=words=edges=flips=partial=0
    for m in range(1,7):
        for reserved,cut in product((False,True),(1,4)):
            groups=defaultdict(list)
            for x in product(range(4),repeat=m):
                c=code(x,reserved,cut)
                groups[c].append(x)
                for inds,g in c:
                    for i,j in combinations(inds,2):
                        v=x
                        for q in list(range(i,j))+list(reversed(range(i,j-1))):
                            v=move(v,q)
                        other=list(x)
                        other[i],other[j]=other[j],other[i]
                        assert v==tuple(other)
                        edges+=1
                words+=1
            for c,actual in groups.items():
                listed=reconstruct(c)
                assert sorted(listed)==sorted(actual)
                assert len(set(map(record,actual)))==1
                seen+=1
                if reserved and c[0][0]==(0,1):
                    for low in range(1,4):
                        size=1<<low
                        complete=len(listed)//size*size
                        partial+=int(complete!=len(listed))
                        for i in range(complete):
                            assert listed[i^1]==move(listed[i],0)
                            flips+=1
    emit("conditional product of uniform permutations", words=words,
         record_classes=seen, legal_paths=edges, reserved_bit_flips=flips,
         incomplete=partial)


def ls():
    # Test all binary functions for k<=3, then three-value and
    # positive examples at k=4. Natural logarithms use float.
    checked=0
    for k in range(2,5):
        perms=list(permutations(range(k)))
        n=len(perms)
        graph=[]
        for i,p in enumerate(perms):
            for a,b in combinations(range(k),2):
                new=list(p)
                new[a],new[b]=new[b],new[a]
                graph.append((i,perms.index(tuple(new))))
        funcs = product(range(3),repeat=n) if k<=3 else (
            tuple(pow(i,t,31)%v for i in range(n)) for t,v in product(range(1,8),[2,3,7]))
        for f in funcs:
            mean=sum(x*x for x in f)/n
            lhs=sum(x*x*log(x*x/mean) for x in f if x)/n
            rhs=2*(2+log(k))/k*sum((f[i]-f[j])**2 for i,j in graph)/n
            assert lhs <= rhs + 1e-12
            checked+=1
    emit("uniform permutation entropy inequality", functions=checked,
         tolerance=1e-12)


if __name__=="__main__":
    fibers()
    ls()
