"""Physical two-tape exercise and separate expanded transition checks."""
from collections import Counter
from itertools import product
from check_sampler import literal,emit,profile
from clock import compile_local,initial,Walk,Buffer


def snapshots(b,width,gates):
    program=compile_local(b,width,gates)
    rows=[]
    for y in range(1<<b):
        h=initial(width,b,y)
        row=[]
        for r in range(len(program)+1):
            row.append((tuple(h.data),h.head))
            if r<b:
                assert h.head==r+1 and h.data==initial(width,b,y).data
            if r<len(program):
                h.apply(program[r],1)
        assert h.head==1
        rows.append(row)
        for r in reversed(range(len(program))):
            h.apply(program[r],-1)
            assert (tuple(h.data),h.head)==row[r]
    return program,rows


def transition(state,act,b,V,L):
    s,x,y,r=state
    j=None
    if act<2 and r<L:
        j=r
        r+=1
    elif 2<=act<4 and r>0:
        r-=1
        j=r
    elif 4<=act<8 and r==L and y<V:
        s,x,y=1-s,y,x
    if j is not None and j<b:
        y=(y&~(1<<j))|((act&1)<<j)
    return s,x,y,r


def reverse_action(st,z,act,b):
    if st==z or act>=4:
        return act
    j=min(st[-1],z[-1])
    return ((act^2)&2)+((st[2]>>j)&1 if j<b else act&1)


def passages(b,V,L):
    # Check every fresh-bit string on a short passage, including a
    # backward crossing of the entire scan before the last ascent.
    for source in [0,(1<<b)-1]:
        count=Counter()
        for bits in range(1<<b):
            st=(0,0,source,0)
            for _ in range(b):
                st=transition(st,1,b,V,L)
            for _ in range(b):
                st=transition(st,2,b,V,L)
            for i in range(L):
                st=transition(st,(bits>>i)&1,b,V,L)
            assert st[2]==bits
            for act in range(16):
                z=transition(st,act,b,V,L)
                if z[0]!=st[0]:
                    count[z[1]]+=1
        assert count==Counter({i:4 for i in range(V)})
    return 4*V


def physical():
    # The m=2 shortcut has one rank per edge. Copy the two input
    # bits as the edge index and set validity to 1 XOR (x0 AND x1).
    b,V,width=2,3,5
    gates=[(1,3),(2,4),(0,),(1,2,0)]
    P,rows=snapshots(b,width,gates)
    L=len(P)
    for i,row in enumerate(rows):
        bits,h=row[-1]
        assert bits[0]==int(i<V) and bits[3]+2*bits[4]==i
    def load(st):
        s,x,y,r=st
        pair=[rows[x][-1],rows[y][r]]
        return Walk(P,b,tuple(Buffer(list(d),h) for d,h in pair[::1-2*s]),s,r)
    ref=literal(3,2,False)
    hist=Counter()
    for st in product(range(2),range(V),range(1<<b),range(L+1)):
        a=load(st).display().data
        hist[ref[a[3]+2*a[4]]]+=1
        for act in range(16):
            w=load(st)
            z=transition(st,act,b,V,L)
            assert w.step(act)==(st[0]!=z[0])
            assert w==load(z)
            inv=reverse_action(st,z,act,b)
            w.step(inv)
            assert w==load(st)
    assert set(hist.values())=={2*(1<<b)*(L+1)}
    from random import Random
    for seed in (71,991,1543):
        rng=Random(seed)
        w=load((1,2,3,L//2))
        tape=w.stop_on_uniform_word(rng)
        assert tape.data[0] and tape.data[3]+2*tape.data[4]<V
    emit('physical',n=3,m=2,phases=L+1,states=sum(hist.values()),counts_per_word=min(hist.values()),
         checked_actions=sum(hist.values())*16,accepted=passages(b,V,L))


def abstract(n,m):
    # Literal one-code-per-word toy with a short clock. The theorem
    # applies to all V,b,L, including the much longer compiled decoder.
    ref=literal(n,m,False)
    V=len(ref)
    b=(V-1).bit_length()
    L=2*b+1
    start=(0,0,0,0)
    seen={start}
    todo=[start]
    hist=Counter()
    crossings=0
    profiles=[profile(n,w) for w in ref]
    while todo:
        st=todo.pop()
        hist[st[1]]+=1
        for act in range(16):
            z=transition(st,act,b,V,L)
            if z!=st:
                inv=reverse_action(st,z,act,b)
                assert transition(z,inv,b,V,L)==st
                assert reverse_action(z,st,inv,b)==act
            if profiles[st[1]]!=profiles[z[1]]:
                crossings+=1
            if z not in seen:
                todo.append(z)
                seen.add(z)
    assert len(seen)==2*V*(1<<b)*(L+1) and len(hist)==V
    assert set(hist.values())=={2*(1<<b)*(L+1)} and crossings>0
    emit('tuple',n=n,m=m,phases=L+1,states=len(seen),crossings=crossings,words=V,
         counts_per_word=min(hist.values()),checked_actions=len(seen)*16,accepted=passages(b,V,L))


if __name__=='__main__':
    physical()
    for n,m in [(3,2),(3,4),(4,4)]:
        abstract(n,m)
