"""An explicitly ordered family of positive-Toffoli circuits.
A letter is target then unordered controls. Lists here are in EXECUTION order.
Read the reverse list in the manuscript's rightmost-first convention.
"""
from itertools import chain,product,combinations,permutations
from collections import Counter,defaultdict
from math import prod, factorial
from sparse import trace,commute,emit

def letter(t,x,y):
    assert len({t,x,y})==3
    return (t,min(x,y),max(x,y))

def polynomial(w):
    # Output corrections by literal squarefree substitution.
    z={}
    for t,x,y in w:
        X=z.get(x,set())^{frozenset([x])}
        Y=z.get(y,set())^{frozenset([y])}
        T=z.setdefault(t,set())
        for a,b in product(X,Y):T.symmetric_difference_update([a|b])
    return {t:frozenset(v) for t,v in z.items() if v}

def check_unique(w):
    # DAG certificate and all weight <=2 corrections using their exact coefficients.
    assert len({g[1:] for g in w})==len(w)
    val=polynomial(w)
    Q=sorted(letter(t,*u) for t,v in val.items() for u in v if len(u)==2)
    assert Q==sorted(w)
    assert all(len(u)>=2 for v in val.values() for u in v)
    back=defaultdict(set)
    for t,x,y in w:back[t].update((x,y))
    done=set()
    for _ in range(len(w)+1):
        more={i for i,S in back.items() if i not in done and all(a in done or a not in back for a in S)}
        if not more:break
        done.update(more)
    assert set(back)==done
    return val

def newlayout():
    k=0
    def fresh():
        nonlocal k
        k+=1
        return k
    return fresh

def chaincase(lengths,exhaustive=False):
    f=newlayout()
    z=f()
    gadgets=[]
    for l in lengths:
        u,v,t=f(),f(),f()
        A,L,R=letter(z,u,v),letter(t,z,v),letter(t,z,u)
        W=tuple(letter(z,f(),f()) for _ in range(l))
        gadgets.append((A,L,W,R))
    counts=Counter()
    m=sum(lengths)+3*len(lengths)
    expected=2*3**(len(lengths)-1)*prod(factorial(l) for l in lengths)
    def order(w):
        return tuple(int(w.index(A)>w.index(R)) for A,L,W,R in gadgets)
    def seed(bits):
        return tuple(chain.from_iterable(((L,)+W+(R,A)) if b else ((A,L)+W+(R,)) for (A,L,W,R),b in zip(gadgets,bits)))
    w=seed([0]*len(lengths))
    out=check_unique(w)
    words=set()
    for bs in product([0,1],repeat=len(lengths)):
        todo=[seed(bs)]
        assert todo[0] not in words
        words.add(todo[0])
        for r in todo:
            assert polynomial(r)==out and order(r)==bs
            counts[bs]+=1
            for i,(a,b) in enumerate(zip(r,r[1:])):
                if commute(a,b):
                    t=r[:i]+(b,a)+r[i+2:]
                    if t not in words:words.add(t);todo.append(t)
        assert counts[bs]==prod(factorial(l) for l in lengths)*2**sum(a!=b for a,b in zip(bs,bs[1:]))
    assert len(words)==expected
    if exhaustive:
        assert {r for r in permutations(w) if polynomial(r)==out}==words
    windows={}
    for h in range(2,m+1):
        cls={b:b for b in counts}
        sets={}
        for w in sorted(words):
            b=order(w)
            for i in range(len(w)-h+1):
                a=sets.setdefault((i,w[:i]+w[i+h:]),b)
                x,y=cls[a],cls[b]
                if x!=y:cls={k:(x if v==y else v) for k,v in cls.items()}
        windows[h]=len(set(cls.values()))
        assert windows[h]==2**sum(l+3>h for l in lengths)
    emit(test="chain",interiors=lengths,all_permutations=factorial(m) if exhaustive else None,
         masses={''.join(map(str,k)):v for k,v in counts.items()},components=windows)

def build(N,edges,H):
    # Realize gap offsets 0,16,32 at each vertex.
    f=newlayout();slots=defaultdict(list);info=[];tiles=[]
    def single():
        return (letter(f(),f(),f()),)
    for e,(i,j) in enumerate(edges):
        assert i<j
        z,u,v,t=f(),f(),f(),f()
        A,L,R=letter(z,u,v),letter(t,z,v),letter(t,z,u)
        def aux(y):return letter(f(),y,f())
        G,J=aux(z),aux(z)
        D,E=aux(t),aux(t)
        P=single()[0];Q=single()[0]
        W=letter(z,P[0],f());B=letter(z,Q[0],f())
        info.append((A,L,R,G,J,D,E,P,Q,W,B))
        slots[i].append(((G,),0,(D,L,W,P),1))
        slots[j].append(((Q,B,R,E),2,(J,),0))
    assert all(len(slots[i])==3 for i in range(N))
    for i in range(N):
        base=(H+80)*i
        for h,(x,c,y,d) in enumerate(slots[i]):
            tiles.append((base+16*h,x,c))
            tiles.append((base+16*h+H,y,d))
    w=[];last=None
    def place(tile):
        nonlocal last
        if w:w.append(letter(f(),w[-1][0],tile[0][0]))
        w.extend(tile)
    for pos,tile,center in sorted(tiles):
        if last is None:extra=center
        else:
            need=extra+pos-center-len(w)-1
            # One length-one tile costs two, a length-two costs three.
            assert need>=7
            place(single());need-=2
            if need%2:
                p=single()[0]
                place((p,aux(p[0])));need-=3
            for _ in range(need//2):place(single())
        place(tile)
        assert len(w)-len(tile)+center==extra+pos
        last=pos
    assert all(not commute(a,b) for a,b in zip(w,w[1:]))
    ids={a:i for i,a in enumerate(w)}
    choices=[]
    for A,L,R,G,J,*_ in info:
        choices.append(((ids[G]+1,ids[L]+1),(ids[R]+1,ids[J]+1)))
        assert all(r-p==H for p,r in choices[-1])
    return w,info,choices

def insert(w,info,gaps):
    out=[]
    events=defaultdict(list)
    for r,k in enumerate(gaps):events[k].append(info[r][0])
    for j in range(len(w)+1):
        out.extend(events[j])
        if j<len(w):out.append(w[j])
    return tuple(out)

def check_graph(N,edges,H,full=False):
    skeleton,info,gaps=build(N,edges,H)
    picks=[x[0][0] for x in gaps]
    word=insert(skeleton,info,picks)
    p=check_unique(word)
    # Check every mixed cubic for the adjacent skeleton, in both execution orders.
    def direct(a,b): # a writes a control of b
        c,=[x for x in b[1:] if x!=a[0]]
        m=frozenset([c,*a[1:]])
        assert len(m)==3
        return m in p[b[0]]
    for a,b in zip(skeleton,skeleton[1:]):
        if a[0] in b[1:]:assert direct(a,b)
        else:assert b[0] in a[1:] and not direct(b,a)
    for r,(A,L,R,G,J,D,E,P,Q,W,B) in enumerate(info):
        assert direct(A,J) and not direct(A,G)
        assert polynomial((L,A,L))==polynomial((R,A,R))
        k=skeleton.index(L);h=skeleton.index(R)
        assert h-k>=3
        # The conjugate packet commutes past everything strictly between.
        touch=set(A+L+R)
        for g in skeleton[k+1:h]:
            if touch.intersection(g):
                assert polynomial((L,A,L,g))==polynomial((g,L,A,L))
    options=0
    for b in product([0,1],repeat=len(edges)):
        v=insert(skeleton,info,[t[h][1]-1 for h,t in zip(b,gaps)])
        assert polynomial(v)==p
        options+=1
    if full:
        for i in range(len(info)):
            for gap in range(len(skeleton)+1):
                inside=any(l<=gap<r for l,r in gaps[i])
                a=picks.copy();a[i]=gap
                assert (polynomial(insert(skeleton,info,a))==p)==inside
    emit(test="graph_word",vertices=N,edges=edges,H=H,letters=len(word),
         wires=len(set(chain.from_iterable(word))),orientations=options,
         placements_tested=(len(skeleton)+1)*len(info) if full else 0)

if __name__=="__main__":
    for L in [[1],[2],[3],[1,1],[1,3],[2,2],[2,3,2],[1,2,3,2]]:
        chaincase(L,sum(L)+len(L)*3<=8)
    K4=list(combinations(range(4),2))
    K33=list(product(range(3),range(3,6)))
    check_graph(4,K4,64,True)
    check_graph(6,K33,64,False)
    check_graph(4,K4,4096,False)
