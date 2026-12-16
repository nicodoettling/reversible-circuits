"""All selector masses, product marginals, and a valid-code path graph."""
from collections import Counter
from fractions import Fraction as F
from random import Random
from itertools import product
from check import identities, evaluate, emit, Tape, Need
from stack import stack_step
from replicas import Flag, ReplicaWalk, options, select


def registers():
    for q in list(range(1,130))+[(1<<256)-1,(1<<512)+1]:
        transitions=0
        for p in (range(q+1) if q<=129 else [1,q//3,q-1]):
            c=Flag(q,p)
            weights=[1<<i for i,b in c.path]
            assert sum(weights)==q
            assert sum(1<<i for i,b in c.path if b)==p
            assert len(weights)<=3*q.bit_length()
            mass=Counter()
            for i,z in enumerate(weights):
                for b in range(8):
                    c.where=i
                    assert c.less()==c.path[i][1]
                    c.move(b)
                    mass[i,c.where]+=z
                    transitions+=1
                assert mass[i,i]>=4*z
                if i:
                    assert 0<mass[i,i-1]==mass[i-1,i]
            assert all(mass[i,j]==mass[j,i] for i,j in mass)
        if q in (1,2,3,7,8,17,64,65,129) or q>129:
            emit('register',q=q,checks=transitions)


def fixed(n,R):
    rows={}
    for w in identities(n,R):
        weights=Counter()
        todo=[((),F(1))]
        while todo:
            tape,p=todo.pop()
            try:
                v=tuple(stack_step(list(w),n,R,Tape(tape),fixed=True))
            except Need as e:
                den=1<<e.args[0]
                todo.extend((tape+(j,),p/den) for j in range(den))
            else:
                weights[v]+=p
        assert sum(weights.values())==1 and weights[w]>=F(1,2)
        rows[w]=weights
    for w,row in rows.items():
        assert all(rows[v][w]==mass for v,mass in row.items())
    emit('replica_fixed',n=n,R=R,size=len(rows))


def display(n,V,a,mu):
    q=options(mu,a,V)
    words={r:identities(n,r) for r in range(0,V+1,2)}
    total=sum(map(len,words.values()))
    weights=Counter()
    for r in words:
        hist=Counter()
        for b,i,coin,j in product(range(q.denominator),range(V),range(2),range(V)):
            hist[select(b<q.numerator,i,coin,j,a,V,r)]+=1
        D=sum(hist.values())
        lengths=[0,a,V,r]
        assert sum(lengths[z]*h for z,h in hist.items())==mu*D
        for z,h in hist.items():
            dest=words[lengths[z]]
            mass=F(h*len(words[r]),D*total*len(dest))
            for w in dest:
                weights[w]+=mass
    assert len(weights)==total and sum(weights.values())==1
    assert all(len({weights[w] for w in layer})==1 for layer in words.values())
    assert sum(len(w)*p for w,p in weights.items())==mu
    emit('display',n=n,V=V,a=a,mu=str(mu),words=total,
         lengths=[str(sum(weights[w] for w in layer)) for layer in words.values()])


def rank_graph(valid,bits,T):
    # Abstract states (active rank, candidate index, phase).
    nodes=set(product(valid,range(1<<bits),range(T+1)))
    def neighbors(x,y,t):
        if t:
            yield x,y,t-1
        else:
            for j in range(bits):
                yield x,y^(1<<j),t
        if t<T:
            yield x,y,t+1
        elif y in valid:
            yield y,x,t
    todo=[next(iter(nodes))]
    seen=set(todo)
    while todo:
        a=todo.pop()
        for b in neighbors(*a):
            assert b in nodes and a in set(neighbors(*b))
            if b not in seen:
                todo.append(b)
                seen.add(b)
    assert seen==nodes
    assert len(set(Counter(x for x,y,t in nodes).values()))==1
    emit('rank_lift',valid=len(valid),bits=bits,T=T,nodes=len(nodes))


if __name__=='__main__':
    registers()
    for n,V in [(2,4),(3,4),(4,4),(4,6)]:
        fixed(n,V)
        for a,mu in [(0,F(1,3)),(0,F(V,2))]+([(2,F(8,3))] if V==6 else []):
            display(n,V,a,mu)
    rank_graph({0,2,3},2,3)
    rank_graph(set(range(27)),5,6)
    for seed in [71,991,1543]:
        rng=Random(seed)
        for n,V,mu in [(3,4,F(4,3)),(4,6,F(8,3)),(9,24,F(17,2))]:
            w=ReplicaWalk(n,mu,V)
            views=Counter()
            for _ in range(8000):
                v=w.step(rng)
                assert len(v)<=V and len(v)%2==0
                assert evaluate(n,v)==tuple(range(n))
                views[w.index]+=1
            emit('replica_replay',n=n,V=V,mu=str(mu),seed=seed,display=dict(views))
