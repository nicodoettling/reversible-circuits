"""All small cut frontiers, ideal split bits and physical changes."""
from collections import Counter
from itertools import product
from fractions import Fraction as Q
from check_prefix import emit


def cut(size,chosen):
    bit=1
    frontier=[]
    def visit(lo,count):
        nonlocal bit
        if count==1 or not (chosen&(((1<<count)-1)<<lo)):
            frontier.append((lo,count))
            return
        bit+=1
        visit(lo,count//2)
        visit(lo+count//2,count//2)
    visit(0,size)
    assert len(frontier)==bit
    return tuple(frontier)


def send(frontier,seed,chosen,b):
    # Preorder on visited vertices. Independent uniform split bits.
    j=1
    vals=[]
    def visit(lo,count,parity):
        nonlocal j
        if (lo,count) in frontier:
            vals.append(parity^(b*((chosen>>lo)&1)))
            return
        split=(seed>>j)&1
        j+=1
        visit(lo,count//2,split)
        visit(lo+count//2,count//2,split^parity)
    visit(0,sum(c for _,c in frontier),seed&1)
    assert j==len(frontier)
    return tuple(vals)


def tests(k):
    size=1<<k
    n=k+5
    totals=choices=0
    for chosen in range(1,1<<size):
        front=cut(size,chosen)
        odd=chosen.bit_count()&1
        laws=[Counter(),Counter()]
        for seed in range(1<<len(front)):
            for b in range(2):
                v=send(front,seed,chosen,b)
                assert (sum(v)&1)==((seed&1)^(b&odd))
                laws[b][v]+=1
                totals+=1
        assert laws[0]==laws[1] and set(laws[0].values())=={1}
        # Address in low k bits, next two are guards, next is the target.
        def act(table,x):
            return x^(((x>>k)&(x>>(k+1))&(table>>(x&(size-1)))&1)<<(k+2))
        moved=0
        for x in range(1<<n):
            y=act(chosen,x)
            assert act(chosen,y)==x
            moved+=x!=y
            for f in (0,1,7,0xaa):
                assert act(chosen,act(f,x))==act(f^chosen,x)
        assert moved==chosen.bit_count()*(1<<(n-k-2))
        choices+=1
    emit("ideal punctured frontier and controlled action",k=k,n=n,
         selected_sets=choices,split_assignments=totals)


def correlation():
    checks=0
    for p0,p1 in product([Q(i,16) for i in range(17)],repeat=2):
        ps=(p0,p1)
        for odd in (0,1):
            # Score means on the two arms. Fair old root parity.
            values=[sum(1-ps[p] if (p^(b&odd)) else ps[p] for p in (0,1))/2
                    for b in (0,1)]
            assert values[0]-values[1]==odd*(p0-p1)
            # Later computation based on visible p' has one common law.
            for old_one in (Q(0),Q(1,3),Q(1,2),Q(1)):
                # For a biased root, the extra term vanishes after fair averaging only.
                signal=(1-old_one)*(2*p0-1)-old_one*(2*p1-1)
                assert signal==p0-p1+(1-2*old_one)*(p0+p1-1)
                checks+=1
    emit("signed square gap for a fair root and finite controls",cases=checks)


if __name__=="__main__":
    for k in (1,2,3):
        tests(k)
    correlation()
