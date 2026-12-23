"""Independent small counts for global Toffoli identities of linear length."""
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations, product, permutations
from math import comb, factorial
from fractions import Fraction
from check_prefix import emit
from check_global import alphabet


def crossing(a,b):
    p,q=a
    r,s=b
    return p<r<q<s or r<p<s<q


def minus(a,b):
    return tuple(i for i in a if i not in b)


def chord_counter(colors,weights):
    """First crossing component recursion with arbitrary labeled weights."""
    @lru_cache(None)
    def count(s,j,mode="mixed"):
        if not s:
            return 1
        if mode=="any":
            return sum(weights[g].get((s[0],x),0)
                       *count(minus(s,(s[0],x)),minus(j,(g,)),"any")
                       for x in s[1:] for g in j)
        total=0
        for a in range(1,len(j)+1):
            if a==len(j) and mode=="connected":
                continue
            for b in combinations(s[1:],2*a-1):
                u=(s[0],)+b
                gaps=tuple(tuple(y for y in s if x<y<z)
                           for x,z in zip(u,u[1:]+(s[-1]+1,)))
                if any(len(g)%2 for g in gaps):
                    continue
                for jj in combinations(j,a):
                    if mode=="mixed" and len({colors[x] for x in jj})>1:
                        continue
                    f=count(u,jj,"connected")
                    if f:
                        total+=f*fill(gaps,minus(j,jj),"any" if mode=="connected" else mode)
        return count(s,j,"any")-total if mode=="connected" else total

    @lru_cache(None)
    def fill(gaps,js,mode):
        if not gaps:
            return int(not js)
        g=gaps[0]
        return sum(count(g,t,mode)*fill(gaps[1:],minus(js,t),mode)
                   for t in combinations(js,len(g)//2))
    return count


def assignments(gs,slots):
    if not gs:
        yield {}
        return
    for p in combinations(slots,2):
        for other in assignments(gs[1:],minus(slots,p)):
            yield {gs[0]:p,**other}


def chords():
    tests=0
    for h in range(1,6):
        s=tuple(range(h*2))
        j=tuple(range(h))
        weights=[{(p,q):(p+2*q+g+g*p)%7 for p,q in combinations(s,2)}
                 for g in j]
        cases=list(product((0,1),repeat=h)) if h<5 else [(0,1,1,0,1)]
        vals=[0]*len(cases)
        for placement in assignments(j,s):
            w=1
            for g,p in placement.items():
                w*=weights[g][p]
            if not w:
                continue
            edges=[(g,b) for g,b in combinations(j,2) if crossing(placement[g],placement[b])]
            for i,c in enumerate(cases):
                if all(c[g]==c[b] for g,b in edges):
                    vals[i]+=w
        for c,v in zip(cases,vals):
            assert chord_counter(c,weights)(s,j)==v
            tests+=1
    emit("weighted mixed-color chord assignments",cases=tests,max_chords=5)


def tree_count(tree,wire=0,restrictions=None):
    """Tree factorization via inclusion-exclusion on covered positions."""
    k=len(tree)*2
    restrictions=restrictions or {}
    incident=defaultdict(list)
    for i,gate in enumerate(tree):
        for u in gate:
            incident[u].append(i)
    total=0
    for size in range(k+1):
        for u in combinations(range(k),size):
            @lru_cache(None)
            def process(w,par=-1,chord=None):
                children=tuple(i for i in incident[w] if i!=par)
                colors=[t[2]==w for t in tree]
                allowed=minus(u,chord or ())
                if len(allowed)<2*len(children):
                    return 0
                weights={g:{} for g in children}
                for g in children:
                    a,b=minus(tree[g],(w,))
                    for p in combinations(allowed,2):
                        if g in restrictions and restrictions[g]!=p:
                            continue
                        if chord and colors[par]!=colors[g] and crossing(chord,p):
                            continue
                        weights[g][p]=process(a,g,p)*process(b,g,p)
                c=chord_counter(colors,weights)
                return sum(c(s,children) for s in combinations(allowed,len(children)*2))
            total+=(-1)**(k-size)*process(wire)
    return total


def truth(n,g):
    a,b,t=g
    return bytes(x^((((x>>a)&(x>>b))&1)<<t) for x in range(1<<n))


def test_tree(tree):
    k=len(tree)*2
    n=k+1
    tables=[truth(n,g) for g in tree] if n<=8 else []
    identity=bytes(range(1<<n)) if n<=8 else None
    good=fixed=0
    for choice in assignments(tuple(range(k//2)),tuple(range(k))):
        decision=all(not crossing(choice[g],choice[h])
                     or (tree[g][2] not in tree[h][:2] and tree[h][2] not in tree[g][:2])
                     for g,h in combinations(choice,2))
        if identity:
            order=[None]*k
            for i,(a,b) in choice.items():
                order[a]=order[b]=i
            out=identity
            for i in order[::-1]:
                out=out.translate(tables[i]+bytes(256-len(tables[i])))
            assert decision==(out==identity)
        good+=decision
        fixed+=decision and choice[0]==(0,2)
    assert tree_count(tree)==good
    assert tree_count(tree,wire=n-1,restrictions={0:(0,2)})==fixed
    emit("tree recursion and direct position choices",tree=tree,length=k,
         truth_table=bool(identity),placements=factorial(k)//2**len(tree),
         valid=good,first_pair_02=fixed)
def native_identities(n,k):
    gates=alphabet(n)
    tables={g:truth(n,g)+bytes(256-(1<<n)) for g in gates}
    def evaluate(w):
        s=bytes(range(1<<n))
        for g in reversed(w):
            s=s.translate(tables[g])
        return s
    first=defaultdict(list)
    for w in product(gates,repeat=k//2):
        first[evaluate(w)].append(w)
    for v in product(gates,repeat=k-k//2):
        for w in first.get(evaluate(v),()):
            yield w+v[::-1]


def connected(w):
    if not w:
        return False
    old=set()
    used=set(w[0])
    while old!=used:
        old=used.copy()
        for g in w:
            if used.intersection(g):
                used.update(g)
    return all(set(g)<=used for g in w)


def certificate(w):
    """Check all choices involved in the local description of each group."""
    groups=defaultdict(list)
    for i,(*c,z) in enumerate(w):
        groups[tuple(c)].append((i,z))
    v=len(set().union(*w))
    t=0
    names=[]
    for c,slots in groups.items():
        assert len(slots)>=2
        support=set(c)|{z for i,z in slots}
        witnesses=[a for a in groups if a!=c and set(a)<=support]
        desc=[]
        for (i,x),(j,y) in combinations(slots,2):
            if x==y:
                desc.append((1,i,j,0,(),x))
            for a in witnesses:
                shared=set(a)&set(c)
                if not shared and set(a)=={x,y}:
                    desc.append((4,i,j,int(x>y),a,None))
                if shared:
                    for side,z,free in ((0,x,y),(1,y,x)):
                        if z in set(a)-shared:
                            desc.append((2+c.index(next(iter(shared))),i,j,side,a,free))
        assert desc
        if len(set(z for i,z in slots))==len(slots):
            t+=1
            assert len(witnesses)>=2
            assert all(any(z not in a for a in witnesses) for i,z in slots)
        if not witnesses:
            assert all(t0%2==0 for t0 in Counter(x for i,x in slots).values())
        _,i,j,_,_,free=min(desc)
        names.extend(z for l,z in slots if l not in (i,j))
        if free is not None:
            names.append(free)
    assert set(names)|set().union(*groups)==set().union(*w)
    assert v<=len(w)+1
    if v==len(w)+1:
        assert all(m==2 for m in Counter(w).values()) and len(groups)*2==len(w)
    return v,t


def all_classes():
    counts=Counter()
    total=Counter()
    for n in range(3,8):
        top=6 if n<=5 else 4
        stats=Counter()
        for k in range(top+1):
            for w in native_identities(n,k):
                total[n,k]+=1
                if connected(w):
                    v,t=certificate(w)
                    stats[k,v,t]+=1
                    if v==n:
                        counts[v,k]+=1
        emit("full native identities and control witnesses",n=n,top=top,
             totals=[total[n,k] for k in range(top+1)],
             connected_by_length_wires_distinct_groups=[list(key)+[v] for key,v in sorted(stats.items())])
    @lru_cache(None)
    def assembly(n,m):
        if not m:
            return 1
        return sum(comb(m-1,k-1)*comb(n,v)*counts[v,k]*assembly(n-v,m-k)
                   for k in range(1,m+1) for v in range(3,n+1))
    for (n,m),v in total.items():
        assert assembly(n,m)==v
    # Plane root normalization on the two smallest tree lengths.
    # Each new child gate contributes an ordered pair of child wire subtrees.
    @lru_cache(None)
    def wire_shapes(h):
        if h==0:
            return ((),)
        return tuple(((a,b,c),)+d for x in range(h) for y in range(h-x)
                     for a in wire_shapes(x) for b in wire_shapes(y)
                     for c in range(3) for d in wire_shapes(h-x-y-1))
    for h in (1,2):
        v=2*h+1
        value=Fraction()
        for shape in wire_shapes(h):
            degree=[]
            gates=[]
            def visit(w,t):
                degree.append(len(t))
                for a,b,c in t:
                    i=1+2*len(gates)
                    edge=(w,i,i+1)
                    gates.append(minus(edge,(edge[c],))+(edge[c],))
                    visit(i,a)
                    visit(i+1,b)
            visit(0,shape)
            scale=v*2**h
            for b in degree:
                scale*=factorial(b)
            value+=Fraction(factorial(v)*tree_count(tuple(gates)),scale)
        assert value==counts[v,2*h]
        emit("root and order weighting against native counts",length=h*2,v=v,
             shapes=len(wire_shapes(h)),total=int(value))


if __name__=="__main__":
    chords()
    for tree in [((0,1,2),),((0,1,2),(2,3,4)),((0,1,2),(3,4,2),(2,5,6)),
                 ((1,2,0),(0,3,4),(4,5,6)),((1,2,0),(0,3,4),(4,5,6),(6,7,8))]:
        test_tree(tree)
    all_classes()
