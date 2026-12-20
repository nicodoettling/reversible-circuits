"""Expose a uniform word's hidden wiring conditionally. Refresh one instruction."""
from board import Board,Menu,Shapes,switches
from cycles import graph,read,marking,marking_index,convert,Decorated


def draw_card(menu,rng):
    """Stationary card via a geometric height, independent of any circuit rank."""
    while True:
        j=menu.top
        while j>=0 and not rng.getrandbits(1):
            j-=1
        if j>=0:
            column=rng.getrandbits(menu.bits)
            if column<len(menu.rows[j]):
                return j,column


def draw_field(kind,rng):
    return draw_card(kind,rng) if isinstance(kind,Menu) else rng.randrange(kind)


def size_order(parts,rng):
    parts=parts.copy()
    while parts:
        d=rng.randrange(sum(len(g) for g,_,_ in parts))
        for i,(g,_,_) in enumerate(parts):
            if d<len(g):
                break
            d-=len(g)
        yield parts.pop(i)


def components(wires,slots,word):
    """Rows are the actual wire set, global positions and corresponding gates."""
    labels={x:x for x in wires}
    for a,b in word:
        x,y=labels[a],labels[b]
        if x!=y:
            labels={z:x if k==y else k for z,k in labels.items()}
    result=[]
    for head in dict.fromkeys(labels.values()):
        g=[a for a in wires if labels[a]==head]
        indices=[i for i,(x,y) in enumerate(word) if labels[x]==head]
        result.append((g,[slots[i] for i in indices],[word[i] for i in indices]))
    return result


def unthread(group,slots,word,rng,check):
    """Peel the chosen root by random upper ports and the Section 36 bijection."""
    n,t=len(group),len(word)
    loc={x:i for i,x in enumerate(group)}
    small=tuple(tuple(sorted((loc[x],loc[y]))) for x,y in word)
    sinks=list(range(n))
    rng.shuffle(sinks)
    G=graph(n,small,rng.getrandbits(t),tuple(sinks))
    g=t//2-n+1
    D=convert(Decorated(G,True,marking(G,True,rng.getrandbits(g))),check)
    lower,mask,perm=read(D.G,check)
    h=sum(x==y for x,y in lower)
    original=[(group[a],group[b]) for a,b in lower]
    kids=components(group[:-1],slots,original)
    wire_marks=marking_index(D.G,D.active)
    ports=[]
    for a,k in [(mask,t-h),(D.dummy,h),(D.bits,h//2),(wire_marks,g-h//2+len(kids))]:
        assert 0<=a<1<<k
        ports.extend((a>>j)&1 for j in range(k))
    assert len(ports)==t+g+len(kids)
    return kids,ports,perm


def validate(N,w):
    if N<2 or len(w)%2 or any(not 0<=a<b<N for a,b in w):
        raise ValueError('bad transposition word')
    names=sorted({x for t in w for x in t})
    p={x:x for x in names}
    for a,b in w:
        p[a],p[b]=p[b],p[a]
    if any(p[x]!=x for x in names):
        raise ValueError('nonidentity endpoint')
    return names


def lift(N,w,rng,table=None,check=False):
    """Sample the conditional ideal instructions. Menu height is ignored here."""
    names=validate(N,w)
    m=len(w)
    b=Board(N,m,table)
    # Product law on unused choices. Exposed coordinates are overwritten below.
    for key,kind in b.kinds.items():
        b.cells[key]=draw_field(kind,rng)
    groups=components(names,list(range(m)),w)
    free,rest=[],[]
    for row in groups:
        (free if len(row[0])==len(row[1])==2 else rest).append(row)
    q,v=len(free),len(names)
    b.front=b.S.front.first[q,v]
    wire,time=[],[]
    rng.shuffle(free)
    for group,pos,small in free:
        rng.shuffle(group)
        rng.shuffle(pos)
        wire.extend(group)
        time.extend(pos)
    stack=[('ordinary',rest)]
    while stack:
        mode,rows=stack.pop()
        n=sum(len(g) for g,_,_ in rows)
        t=sum(len(p) for _,p,_ in rows)
        items=list(size_order(rows,rng))
        if not items:
            continue
        members,slots,block=items[0]
        if len(items)>1:
            # Leave the remaining components unordered until their own turn.
            stack.append((mode,items[1:]))
        a,k=len(members),len(slots)
        root=rng.choice(members)
        i,j=len(wire),len(time)
        wire.append(root)
        held=[(p,x) for p,(x,y) in zip(slots,block) if x==y]
        rng.shuffle(held)
        rest=[(p,(x,y)) for p,(x,y) in zip(slots,block) if x!=y]
        h=len(held)
        time.extend(p for p,x in held)
        b.set_choice(i,mode,n,t,(a,k,h))
        if a>1:
            # Supply tags after the actual order within this branch is known.
            group=sorted(set(members)-{root})+[root]
            kids,ports,perm=unthread(group,[p for p,g in rest],
                                    [g for p,g in rest],rng,check)
            for s,z in enumerate(ports):
                b.cells['port',i,s]=z
            order=list(range(b.Q))
            rng.shuffle(order)
            it=iter(perm)
            order=[next(it) if z<a-1 else z for z in order]
            for s,z in enumerate(switches(b.Q,order)):
                b.cells['sink',i,s]=z
            stack.append(('tags',(i,j,a,held)))
            stack.append(('tagged',kids))
        else:
            assert h==k
        # Resolve all completed tags before the next sibling.
        while stack and stack[-1][0]=='tags':
            _,(i0,j0,a0,marks)=stack.pop()
            assert len(wire)==i0+a0
            for z,(pos,tag) in enumerate(marks):
                b.cells['tag',j0+z,a0]=wire[i0:i0+a0].index(tag)
    assert len(wire)==v and len(time)==m
    used=set(wire)
    # Uniform ordered prefix of the complement without a scan through N.
    for _ in range(b.Q-v):
        x=rng.randrange(N-len(used))
        for z in sorted(used):
            if z<=x:
                x+=1
            else:
                break
        wire.append(x)
        used.add(x)
    b.set_orders(wire,time)
    if check:
        assert b.word(True)==tuple(w)
    return b


def refresh(b,kind,index,rng):
    """Heat bath for one independent ideal block. Never ranks a word."""
    if kind=='front':
        b.front=draw_card(b.S.front,rng)
    elif kind in ('wire','time'):
        key=kind,index
        b.cells[key]=draw_field(b.kinds[key],rng)
    else:
        assert kind=='branch'
        for key,rule in b.groups[2]:
            if key[1]==index:
                b.cells[key]=draw_field(rule,rng)


def step(N,w,rng,table=None,check=False):
    """One exact reversible step directly on words, expected polynomial work."""
    if not w or N==2 or not rng.getrandbits(1):
        return tuple(w)
    b=lift(N,w,rng,table,check)
    kind=('front','wire','time','branch')[rng.getrandbits(2)]
    index=rng.randrange(b.Q if kind=='wire' else b.m)
    refresh(b,kind,index,rng)
    return b.word(check)
