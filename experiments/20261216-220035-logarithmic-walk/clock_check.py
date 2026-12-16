"""Audit the physical memory, dirty cleanup phases included."""
from collections import Counter
from itertools import product
from random import Random
from walk import tiny_circuit, Directed, Reversible
from verify import Source, SEEDS, profile, emit, identities


def freeze(walk):
    return (walk.phase,bytes(walk.active),bytes(walk.pending))


def load(walk,state):
    t,x,y = state
    walk.phase,walk.active,walk.pending = t,bytearray(x),bytearray(y)


def audit(c,valid,chain):
    walk = chain(c,valid[0])
    mu = Counter()
    for x in valid:
        for y in range(1<<c.b):
            walk = chain(c,x)
            if chain is Reversible:
                walk.pending = c.blank(y)
                for _ in range(len(c.program)+1):
                    mu[freeze(walk)] += 1
                    walk.move(0,0)
            else:
                # The stationary flux into an excursion is one unit.
                for j in range(walk.k):
                    mu[freeze(walk)] += 1<<(walk.k-j)
                    walk.move(1)
                for j in range(walk.duration):
                    mu[freeze(walk)] += 1
                    walk.move(y>>j&1)
                assert walk.phase==0 and walk.pending==c.blank()
    nu,display = Counter(),Counter()
    switches = crossings = 0
    null = 0
    if chain is Reversible:
        choices = [(i,j) for i in range(8) for j in range(1<<walk.bit_cost)]
    else:
        choices = [(0,),(1,)]
    for s,a in mu.items():
        w = c.display(s[1])
        display[w] += a
        for coin in choices:
            load(walk,s)
            walk.move(*coin)
            z = freeze(walk)
            nu[z] += a
            assert z in mu
            if s==z:
                null+=1
            if s[1]!=z[1]:
                switches+=1
                crossings+=int(profile(c.n,w)!=profile(c.n,c.display(z[1])))
            if chain is Reversible:
                walk.move(1-coin[0] if coin[0] in (0,1) and s!=z else coin[0],coin[1])
                assert freeze(walk)==s
    assert all(nu[s]==v*len(choices) for s,v in mu.items())
    assert len(set(display.values()))==1 and set(display)==identities(c.n,c.m)
    assert crossings and null
    emit('stationary',chain=chain.__name__,n=c.n,m=c.m,states=len(mu),
         ranks=len(valid),b=c.b,words=len(display),gates=len(c.program),
         directed_branches=sum(nu[s]>0 for s in nu)*len(choices),
         switches=switches,profile_changes=crossings)


def main():
    for mult in [1,2]:
        source = Source(3,2)
        c = tiny_circuit(3,2,source.bits+mult-1,lambda i:source.decode(i//mult))
        valid = [i for i in range(1<<c.b) if c.display(c.decode(i)) is not None]
        for rule in Reversible,Directed:
            audit(c,valid,rule)
    for n,m in [(3,4),(4,4),(4,6)]:
        source = Source(n,m)
        c = tiny_circuit(n,m,source.bits,source.decode)
        for seed in SEEDS:
            rng = Random(seed)
            x,y = rng.randrange(source.total),rng.randrange(1<<source.bits)
            walk = Reversible(c,x)
            for i in range(c.b):
                if y>>i&1:
                    walk.move(2,i)
            for i in range(len(c.program)):
                walk.move(0,0)
            assert c.display(walk.pending)==source.decode(y)
            walk.move(3,0)
            assert c.display(walk.active)==(source.decode(y) or source.decode(x))
            for i in range(len(c.program)):
                walk.move(1,0)
            assert walk.pending==c.blank(x if y<source.total else y)
        emit('clock_roundtrip',n=n,m=m,b=c.b,gates=len(c.program),seeds=SEEDS)
    source = Source(3,4)
    c = tiny_circuit(3,4,source.bits,source.decode)
    for seed,rule in product(SEEDS,(Reversible,Directed)):
        rng = Random(seed)
        walk = rule(c,0)
        pairs = 0
        for _ in range(200000):
            old = walk.active
            walk.step(rng)
            if old is not walk.active:
                assert c.display(walk.active) is not None
                pairs += 1
        emit('trajectory',n=3,m=4,chain=rule.__name__,seed=seed,
             steps=200000,swaps=pairs)


if __name__=='__main__':
    main()
