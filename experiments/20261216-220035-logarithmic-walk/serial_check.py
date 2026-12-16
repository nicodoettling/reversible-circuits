"""Drive the bounded-step sorted-transfer implementation without a circuit."""
from random import Random
from collections import Counter
from stream import partitions
from itertools import product
from serial import Walk, Tables, Records, BITS
from verify import emit, evaluate, SEEDS, profile, identities
from records import alphabet


class Tape:
    def __init__(self,r):
        self.r = r

    def getrandbits(self,k):
        assert 0<k<=BITS
        out = self.r&((1<<k)-1)
        self.r >>= k
        return out


def drive(walk,r,expected):
    walk.rng = Tape(r)
    old = walk.active
    count,clean = 0,0
    while True:
        count+=1
        decision = walk.advance()
        if decision is not None:
            break
        assert walk.active is old
    assert walk.rng.r==0 and decision==(expected is not None)
    if decision:
        assert tuple(walk.active)==expected
    else:
        assert walk.active is old
    while walk.busy:
        walk.advance()
        clean+=1
    assert clean==6*walk.n+walk.T+2*walk.tab.space+walk.m+1
    assert not any(walk.index) and not any(walk.pending)
    return count,clean


def small(n,m):
    src = Records(n,m)
    table = Tables(src)
    w = Walk(table,range(n),[(0,1)]*m,None)
    good = set()
    times = []
    for word in sorted(identities(n,m)):
        tape = word+((0,0,0),)*(src.T-m)
        g,r = src.encode(tape)
        assert tuple(range(n))==g
        t,c = drive(w,r,word)
        times.append(t)
        good.add(word)
    for r in (0,src.size-1,src.size,(1<<src.bits)-1):
        if r < 1<<src.bits:
            drive(w,r,src.decode(w.g,r))
    emit('serial_words',n=n,m=m,words=len(good),limbs=table.space,clean=c,
         shortest=min(times),longest=max(times))


def records():
    src = Records(3,2,3)
    tab = Tables(src)
    visits = set()
    for tape in product(alphabet(3),repeat=src.T):
        g,r = src.encode(tape)
        if g!=(0,1,2):
            continue
        w = Walk(tab,g,[(0,1)]*2,None)
        drive(w,r,src.decode(g,r))
        visits.add(r)
    emit('serial_holds',n=3,m=2,T=3,ranks=len(visits))


def long(n,m):
    src = Records(n,m)
    table = Tables(src)
    word = ((0,1),)*m
    g,rank = src.encode(word+((0,0,0),)*(src.T-m))
    walk = Walk(table,g,word,None)
    cost,clean = drive(walk,rank,word)
    emit('serial_long',n=n,m=m,bits=src.bits,steps=cost,cleanup=clean,
         limbs=table.space)
    if n==3 and m%2==0:
        for seed in SEEDS:
            walk.rng = Random(seed)
            old = tuple(walk.active)
            t = attempts = 0
            while True:
                result = walk.step()
                t+=1
                if result is None:
                    continue
                attempts+=1
                if result:
                    break
            assert evaluate(n,walk.active)==tuple(range(n))
            emit('serial_success',n=n,m=m,steps=t,trials=attempts,seed=seed,
                 edits=sum(x!=y for x,y in zip(old,walk.active)),
                 component_change=profile(n,old)!=profile(n,walk.active))
            while walk.busy:
                walk.step()



def widths(n,m):
    src = Records(n,m)
    tab = Tables(src)
    w = Walk(tab,range(n),[(0,1)]*m,None)
    times = (0,1,2,src.T//3,src.T//2,src.T-1)
    count = 0
    for a in partitions(n):
        w.size[:] = a+(0,)*(n-len(a))
        w.order[:] = list(reversed(range(n)))
        for s in times:
            for _ in w._width(s):
                pass
            exact = sum(w._digit(i)<<(BITS*i) for i in range(tab.space))
            assert exact==src.capacity(a,s)
            count+=1
    emit('serial_widths',n=n,m=m,times=times,checks=count)


def variable():
    # A finite four-rank experiment. The durations are measured on
    # actual serial branches. The fourth rank is a rejection.
    src = Records(3,2)
    tab = Tables(src)
    words = sorted(identities(3,2))
    w = Walk(tab,range(3),words[0],None)
    times = []
    for z in words+[None]:
        rank = src.size if z is None else src.encode(z+((0,0,0),)*(src.T-2))[1]
        t,clean = drive(w,rank,z)
        times.append(t)
    assert len(set(times[:3]))>1
    # Four outgoing equally weighted lanes per ready state. Each
    # deterministic path carries unit flow, including dirty states.
    before,after,bad = (Counter() for _ in range(3))
    def data(s):
        x,r,t = s
        return x if t<times[r] or r==3 else r
    for x in range(3):
        for r,t in enumerate(times):
            # One branch state for every pre- and post-switch tick.
            old = (x,-1,0)
            for u in range(t+clean):
                new = (x,r,u)
                before[old]+=1
                after[new]+=1
                old = new
            before[old]+=1
            after[(data(old),-1,0)]+=1
            bad[x]+=1+t
            bad[data(old)]+=clean+t
    assert before==after
    display = Counter()
    for s,a in before.items():
        display[data(s)] += a
    assert len(set(display.values()))==1
    assert len(set(bad.values()))>1
    emit('variable_occupation',times=times,cleanup=clean,states=len(before),
         stationary=list(display.values()),biased=[bad[i] for i in range(3)])


if __name__=='__main__':
    variable()
    for args in [(3,82),(4,118),(8,272)]:
        widths(*args)
    records()
    for args in [(2,0),(2,2),(3,4),(4,4),(4,6)]:
        small(*args)
    for args in [(3,82),(4,117)]:
        long(*args)
