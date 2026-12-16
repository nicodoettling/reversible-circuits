"""Finite exact audits of the two decoders. No statistical inferences."""
from collections import Counter, defaultdict
from itertools import product, permutations, combinations
from math import prod, factorial, comb
from fractions import Fraction as F
from random import Random
import json
from records import Records, branches, alphabet, schedule, potential
from stream import (partitions, types, connected, unrestricted, Source,
                    ConnectedRanks, StreamRanks)
from check import profile, evaluate, identities
from fixed import direct

SEEDS = (71,991,1543)


def emit(test,**args):
    print(json.dumps(dict(test=test,**args),sort_keys=True),flush=True)


def shape(n):
    D = comb(n,2)+n*n
    params = schedule(n)
    H = sum(F(1,j) for j in range(1,n+1))
    first = next(i for i,(b,z) in enumerate(params) if b*n*H<=1)
    times = sorted({0,1,first//2,first-1,first,(first+len(params))//2,
                    len(params)-2,len(params)-1})
    worst = F(0)
    rows = 0
    forms = list(partitions(n))
    table = {a:tuple((i,j,c if c[-1] else c[:-1])
                     for i,j,c in branches(a)) for a in forms}
    for t in times:
        now = {a:potential(a,*params[t]) for a in forms}
        nxt = {a:potential(a,*params[min(t+1,len(params)-1)]) for a in forms}
        for a,k in now.items():
            f = F(factorial(n),prod(map(factorial,a)))
            if t==0:
                assert k>=f
            if t==len(params)-1:
                assert k<8
            if len(a)==1:
                assert k==1
                continue
            drift = sum((a[i]+1)*a[j]*(k-now[c]) for i,j,c in table[a])
            expected = k-drift/D
            assert expected<=nxt[a],(t,a)
            # Directly check integer widths, including the terminal override.
            parent = int(D**(t+1)*nxt[a]/f)
            non = D-sum((a[i]+1)*a[j] for i,j,c in table[a])
            w = non*(int(D**t*k/f) if t else 1)
            for i,j,c in table[a]:
                w += a[j]**2*(int(D**t*now[c]*(a[i]+1)/a[j]/f) if t else 1)
            assert w<=parent
            ratio = D*(k-nxt[a])/drift
            if ratio>worst:
                worst, witness = ratio,(t,a)
            rows += 1
    emit('potential',n=n,first=first,steps=len(params)-1,times=times,
         shapes=len(forms),rows=rows,max_drift_used=float(worst),witness=witness)


def tapes(n,m,T):
    code = Records(n,m,T)
    counts, ids, rejected = Counter(),set(),0
    # Iterate literal tapes, then independently enumerate the public tree.
    for tape in product(alphabet(n),repeat=T):
        g,r = code.encode(tape)
        w = tuple(t for t in tape if len(t)==2)
        assert g==evaluate(n,w) and (g,r) not in ids
        ids.add((g,r))
        assert code.recover(g,r)==tape
        if len(w)==m:
            counts[g,w]+=1
        else:
            rejected+=1
    assert len(counts)==comb(n,2)**m and set(counts.values())=={code.multiplicity}
    leaves = 0
    def visit(P,L,s,base):
        nonlocal leaves
        if not s:
            leaves+=1
            for g in permutations(range(n)):
                if code.recover(g,base) is not None:
                    ids.remove((g,base))
                else:
                    assert (g,base) not in ids
            return
        r = base
        for _,Q,R,width in code.children(P,L,s):
            visit(Q,R,s-1,r)
            r+=width
        end = base+code.capacity(tuple(sorted(map(len,P),reverse=True)),s)
        assert r<=end
        if r<end:
            assert code.recover(tuple(range(n)),r) is None
            assert code.recover(tuple(range(n)),end-1) is None
    visit(code.start,code.start,T,0)
    assert not ids
    emit('public_tree',n=n,m=m,T=T,leaves=leaves,bits=code.bits,
         words=len(counts),multiplicity=code.multiplicity,wrong_swaps=rejected)


def words(n,t):
    groups = defaultdict(Counter)
    labels = tuple(range(n))
    for w in product(combinations(labels,2),repeat=t):
        g = evaluate(n,w)
        groups[g]['all']+=1
        if n==1 or (t and len(profile_any(n,w))==1):
            groups[g]['connected']+=1
    for g in permutations(labels):
        nu = types(direct.cycle_type(g))
        assert unrestricted(nu,t)[t]==groups[g]['all']
        assert connected(nu,t)==groups[g]['connected']
    emit('literal_products',n=n,t=t,products=len(groups),words=comb(n,2)**t,
         connected=sum(r['connected'] for r in groups.values()))


def profile_any(n,w):
    p = list(range(n))
    for a,b in w:
        x,y = p[a],p[b]
        p = [x if c==y else c for c in p]
    return set(p)


def diag(n,subset):
    hist = Counter()
    for w in subset:
        assert evaluate(n,w)==tuple(range(n))
        hist['types'] += len(profile(n,w))
        hist['repeats'] += sum(a==b for a,b in zip(w,w[1:]))
        for i,t in enumerate(w):
            hist['edge',i,t]+=1
            hist['prefix',i,direct.cycle_type(evaluate(n,w[:i+1]))]+=1
            for j in (2,3,4,5):
                if i+j<=len(w):
                    hist['block',i,j,direct.cycle_type(evaluate(n,w[i:i+j]))]+=1
        hist['multiplicity',tuple(sorted(Counter(w).values()))]+=1
        hist['weighted',profile(n,w)]+=1
    return hist


def fixed(n,m,limit=None):
    ref = identities(n,m)
    code = Source(n,m,limit)
    valid = [w for i in range(1<<code.bits) if (w:=code.decode(i)) is not None]
    assert len(valid)==len(ref)==code.total and set(valid)==ref
    assert diag(n,ref)==diag(n,valid)
    # Force the actual connected recursion also on the small mandatory lists.
    ranks = StreamRanks()
    exact = {w for w in ref if len(profile_any(n,w))==1}
    full = {tuple(ranks.decode(tuple(range(n)),m,r)) for r in range(len(exact))}
    assert exact==full
    emit('fixed',n=n,m=m,forced=limit,limit=code.limit,bits=code.bits,
         literal=len(valid),width=code.size,full=len(full),
         profiles=len({profile(n,w) for w in valid}),
         acceptance=str(F(code.total,1<<code.bits)))


def replay(n,m):
    code = Records(n,m)
    choices = tuple(combinations(range(n),2))
    for seed in SEEDS:
        rng = Random(seed)
        for rep in range(12):
            w = [rng.choice(choices) for i in range(m)]
            tape = w+[(i,i,rng.randrange(n)) for i in rng.choices(range(n),k=code.T-m)]
            rng.shuffle(tape)
            word = tuple(t for t in tape if len(t)==2)
            g,r = code.encode(tape)
            assert g==evaluate(n,word) and code.decode(g,r)==word
        emit('roundtrip',n=n,m=m,T=code.T,bits=code.bits,seed=seed,trials=12)


if __name__=='__main__':
    for n in range(1,5):
        for t in range(7):
            words(n,t)
    for n in (5,6):
        old = ConnectedRanks()
        for row in partitions(n):
            for t in range(12):
                assert connected(types(row),t)==old.count(tuple(sorted(row)),t)
        emit('old_recursion',n=n,rows=12*len(list(partitions(n))))
    for n,m in [(2,0),(2,2),(2,6),(3,2),(3,4),(4,4),(4,6),(3,8)]:
        fixed(n,m)
    fixed(3,8,2)
    for n,m in [(4,1),(3,-2),(1,4)]:
        try:
            Source(n,m)
        except ValueError:
            continue
        raise AssertionError('failed input check')
    for n in range(2,17):
        shape(n)
    for n,m,T in [(2,0,0),(2,1,5),(3,2,3),(4,2,2)]:
        tapes(n,m,T)
    for n,m in [(3,4),(4,6),(8,16)]:
        replay(n,m)
    for n in (3,4,8,16,32,64):
        D = comb(n,2)+n*n
        M = (len(schedule(n))-1)*comb(n,2)
        m = 2*((M+2*D-1)//(2*D))
        code = Records(n,m)
        assert code.T>=len(code.params)-1 and code.params[-1][0]*n*n<=1
        # The lower bound d^m / n! suffices for the identity.
        lower = F(comb(n,2)**m*code.multiplicity,factorial(n)*(1<<code.bits))
        assert lower>F(1,16*(code.T+1))
        emit('threshold',n=n,m=m,T=code.T,bits=code.bits,p_lower=float(lower))
    for n,m in [(5,8),(10,12),(20,30),(64,44),(256,60)]:
        c = Source(n,m)
        emit('width',n=n,m=m,cutoff=c.limit,bits=c.bits,
             ratio=float(F(c.size,c.total)),p=float(F(c.total,1<<c.bits)))
