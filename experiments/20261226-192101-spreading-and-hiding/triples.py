"""Deterministic checks for the three-tag parity argument."""
from collections import Counter
import itertools as it
import math
from fractions import Fraction as Q
from colors import gate,table,emit,gates,support

def pattern(u,v,s,r,flavor):
    A=gate(v,s,u)
    B=gate(r,s,v) if flavor==1 else gate(u,s,r)
    return A,B,A

def ordered_alternatives(word,extra=2):
    # All four outputs have to be targeted. Match every eligible control pair
    # using the current truth table on all assignments, as each increment is final.
    names=tuple(range(10+extra))
    image=table(word,names)
    initial=table((),names)
    targets=[i for i in names if image[i]!=initial[i]]
    assert len(targets)==4
    def visit(path,current,left):
        if not left:
            assert current==image
            yield path[::-1]
            return
        for t in left:
            delta=current[t]^image[t]
            for a,b in it.combinations(names,2):
                if t in (a,b) or current[a]&current[b]!=delta:continue
                updated=current[:t]+(image[t],)+current[t+1:]
                yield from visit(path+((a,b,t),),updated,[j for j in left if j!=t])
    return set(visit((),initial,targets))
def local():
    total=Counter()
    for flavor in (1,2):
        for u,v,s,r in it.permutations(range(4)):
            x=pattern(u,v,s,r,flavor)
            y=pattern(v,u,s,r,flavor)
            assert x!=y and table(x)==table(y)
            assert table(x[:2])!=table(x[1:])
            assert Counter(x)[x[1]]==1 and Counter(y)[y[1]]==1
            total["recognizable_patterns"]+=1
        for u,v in ((0,1),(1,0)):
            A,B,_=pattern(u,v,2,3,flavor)
            P,Q=gate(4,5,6),gate(7,8,9)
            for x,y in ((A,B),(B,A)):
                positions=set(p for p in it.permutations((x,y,P,Q)) if p.index(x)<p.index(y))
                assert len(positions)==12
                assert ordered_alternatives((P,x,Q,y))==positions
                total["double_tag_inputs"]+=1
                total["ordered_representations"]+=len(positions)
            # One two-marker move, then a joint window at offset one, its output held fixed.
            # The exchange changes the first two states only.
            seq=[]
            for outer,inner,_ in (pattern(u,v,2,3,flavor),pattern(v,u,2,3,flavor)):
                p=(outer,P,inner,Q,outer)
                t=(P,outer,Q,inner,outer)
                seq.append((p,t))
                assert table(p[:4])==table(t[:4])
                assert len(ordered_alternatives(t[:4]))==12
                assert p[-1]==t[-1]
            assert table(seq[0][1][1:],range(10))==table(seq[1][1][1:],range(10))
            total["orbit_checks"]+=1
    emit(check="three-tag changes and all possible two-tag expressions on twelve names",**total)

def shared():
    # Allow one common wire between the two companions.
    # In the repeated-target case the two increments xor to a truth set of
    # size 3/8, forcing this particular target twice among the four toggles.
    n=11
    base=table((),range(n))
    count=Counter()
    for a,b in it.product(range(4,7),range(7,10)):
        q=list(range(10))
        q[b]=a
        h=gate(*q[4:7])
        j=gate(*q[7:10])
        for pair in ((h,j),(j,h)):
            for typ in (1,2):
                g=pattern(0,1,2,3,typ)
                for tags in (g[:2],g[1:]):
                    word=tags+pair
                    image=table(word,range(n))
                    valid={p for p in it.permutations(word) if table(p,range(n))==image}
                    assert len(valid) in (6,12) and all(p.index(tags[0])<p.index(tags[1]) for p in valid)
                    if a!=6 or b!=9:
                        assert ordered_alternatives(word,1)==valid
                        count["unique_target_orders"]+=len(valid)
                        continue
                    assert (image[6]^base[6]).bit_count()==3*(1<<n)//8
                    options={t:list(it.combinations([i for i in range(n) if i!=t],2))
                             for t in (6,tags[0][-1],tags[1][-1])}
                    def rec(path,cur,left):
                        if not left:
                            assert cur==image
                            yield path[::-1]
                            return
                        for t in set(left):
                            for i,k in options[t]:
                                v=cur[t]^(cur[i]&cur[k])
                                if left.count(t)==1 and v!=image[t]:continue
                                updated=cur[:t]+(v,)+cur[t+1:]
                                rest=list(left)
                                rest.remove(t)
                                yield from rec(path+((i,k,t),),updated,rest)
                    assert set(rec((),base,[6,6,tags[0][-1],tags[1][-1]]))==valid
                    count["double_target_orders"]+=len(valid)
    emit(check="all placements of one shared companion wire",**count)

def variation():
    for n in (4,5,6,7,10):
        alphabet=gates(n)
        seen=set()
        records=[]
        for z in it.permutations(range(n),4):
            u,v,s,r=z
            for typ in (1,2):
                w=pattern(u,v,s,r,typ)
                x=pattern(v,u,s,r,typ)
                assert w not in seen
                seen.add(w)
                records.append((alphabet.index(w[1]),alphabet.index(x[1])))
        assert len(seen)==2*math.prod(range(n-3,n+1))
        reachable={0}
        while True:
            x={v for u,v in records if u in reachable}
            if x<=reachable:break
            reachable|=x
        assert len(reachable)==len(alphabet)
        cuts=0
        ratio=Q(1000)
        if n==4:
            for mask in range(1,(1<<len(alphabet))-1):
                red=mask.bit_count()
                left=sum((mask>>i^mask>>j)&1 for i,j in records)
                assert left*8*len(alphabet)>=len(records)*min(red,len(alphabet)-red)
                ratio=min(ratio,Q(left*len(alphabet),len(records)*min(red,len(alphabet)-red)))
                cuts+=1
        emit(check="letter graph",width=n,gates=len(alphabet),oriented_patterns=len(seen),
             connected=True,cuts=cuts,minimum_cut_ratio=None if not cuts else str(ratio))

def solve_resolvent(nodes,adj,mark,b):
    # (b^-2 + Q)^-1 on three-subsets with counting measure.
    N=len(nodes)
    A=[]
    for j,u in enumerate(nodes):
        line=[Q(-adj[u,v],24) for v in nodes]
        line[j]+=Q(1,b*b)-sum(line)
        line.append(Q(int(mark(u))))
        A.append(line)
    for i in range(N):
        den=A[i][i]
        assert den>0
        A[i]=[x/den for x in A[i]]
        for j in range(N):
            if i==j:continue
            val=A[j][i]
            if val:A[j]=[x-val*y for x,y in zip(A[j],A[i])]
    return sum(A[i][-1] for i,u in enumerate(nodes) if mark(u))/N

def subsets():
    for b in range(4,13):
        nodes=list(it.combinations(range(b),3))
        adj=Counter()
        for u in nodes:
            for i in range(b-3):
                for p in it.permutations(range(i,i+4)):
                    v=tuple(sorted(x if x<i or x>=i+4 else p[x-i] for x in u))
                    adj[u,v]+=1
        assert all(m==adj[v,u] for (u,v),m in adj.items())
        cube=list(it.product(range(b-2),repeat=3))
        def compress(x):
            return tuple(k+i for i,k in enumerate(sorted(x)))
        cnt=Counter(compress(x) for x in cube)
        assert sorted(cnt)==nodes and min(cnt.values())==1 and max(cnt.values())<=6
        bound=Counter()
        for x in cube:
            for i in range(3):
                for a in (x[i]-1,x[i]+1):
                    if 0<=a<b-2:
                        s,t=compress(x),compress(x[:i]+(a,)+x[i+1:])
                        assert adj[s,t]>=1 and sum(abs(q-r) for q,r in zip(s,t))==1
                        bound[s,t]+=1
        assert max(bound.values())<=36
        f=lambda t:t[2]-t[0]==2
        g=solve_resolvent(nodes,adj,f,b) if b<=8 else None
        emit(check="three-subset generator",sites=b,states=len(nodes),oriented_edges=len(bound),
             largest_preimage=max(bound.values()),consecutive_triple_resolvent=None if g is None else str(g))

if __name__=="__main__":
    local()
    shared()
    variation()
    subsets()
