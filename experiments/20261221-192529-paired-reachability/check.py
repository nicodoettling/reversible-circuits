"""Finite controls for the distance comparison. No unproved complexity input used."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
import importlib.util
from itertools import product
from json import dumps
from pathlib import Path


file = Path(__file__).resolve().parents[1] / '20261221-141808-unmarked-clock' / 'check.py'
spec = importlib.util.spec_from_file_location('clockproof',file)
clockproof = importlib.util.module_from_spec(spec)
spec.loader.exec_module(clockproof)


def emit(case, **data):
    print(dumps(dict(test=case, **data),sort_keys=True))


def geometry():
    # Width three is only a finite model of legal four-slot substitutions.
    c = clockproof.Chain(8)
    words = c.words
    index = {x:i for i,x in enumerate(words)}
    sig = clockproof.signature
    sigs = list(map(sig,words))
    crosses = 0
    for v,row in enumerate(c.R):
        for x,g in enumerate(row):
            for y in g:
                assert sigs[x] == sigs[y]
                if v not in (0,4) and sig(words[x][:4]) != sig(words[y][:4]):
                    crosses += 1
    assert crosses
    pairs = 0
    total = sum(len(g) for row in c.R for g in row)
    for x in range(c.n):
        for p,q in product(c.R[0][x],c.R[4][x]):
            y = index[words[p][:4]+words[q][4:]]
            assert y in c.R[4][p] and y in c.R[0][q]
            assert sigs[x]==sigs[y]
            pairs += 1
    emit('native paths',width=3,length=8,words=c.n,ordered_edits_including_self=total,
         changes_across_cut=crosses,two_step_joined_paths=pairs)
    # First half with a random one-letter suffix. Fixed four-letter adjacent roots.
    c = clockproof.Chain(5)
    for t in (0,1,2):
        hit = c.powers([int((i*i+i//7)%13<4) for i in range(c.n)],t)[-1]
        hitr = c.proj(hit,0)
        pairs = 0
        for g in c.blocks[0]:
            for x,y in product(g,repeat=2):
                assert hitr[x]==hitr[y] and (hit[x]-hitr[x])-(hit[y]-hitr[y])==hit[x]-hit[y]
                pairs += 1
        emit('prefix cancellation',attempts=t,ordered_edges=pairs)


def labels():
    for d, length, w in [(3,1,2),(3,3,7),(4,2,4),(5,4,11)]:
        cnt = Counter(v%w for v in range(d**length))
        tv = sum(abs(Q(cnt[i],d**length)-Q(1,w)) for i in range(w))/2
        assert tv<=Q(w,d**length)
        emit('gate suffix to mark',alphabet=d,letters=length,marks=w,tv=str(tv))
    # Enumerate deterministic tests and all branch-one label errors on a toy sample.
    # A test uses (mark,release), while the true label can depend on other parts.
    dom = list(product(range(2),repeat=2))
    masses = {0:[1,3,3,1],1:[2,2,0,4]}
    for weights in [(1,1),(2,1),(3,2)]:
        tv = abs(Q(weights[0],sum(weights))-Q(1,2))
        cases = 0
        for pred in product(range(2),repeat=4):
            beta = sum(Q(masses[1][i]-masses[0][i],8)*pred[i] for i in range(4))
            if beta<0:
                continue
            for overlap in product(range(2),repeat=4):
                succ = lam = 0
                for b,i in product(range(2),range(4)):
                    p = Q(weights[dom[i][0]]*masses[b][i],8*sum(weights))
                    lam += p*b*overlap[i]
                    succ += p*(pred[i]==b*(1-overlap[i]))
                assert succ>=Q(1,2)+beta/2-tv-lam
                assert beta<=4*max(lam,succ-Q(1,2))+2*tv
                cases += 1
        emit('true labels',weight=weights,cases=cases)


def product_images():
    # All truth sets on three blocks of one bit plus a free tail bit, image {0}.
    # The per-block one-sided acceptance bound is exactly 1/2.
    for k in (1,2,3):
        q = 0
        maxima = [Q(0)]*k
        for bits in range(0,1<<(2**(k+1)),4):
            # Reject the entire image including both tail choices.
            tab = [bits>>j&1 for j in range(2**(k+1))]
            den = len(tab)
            init = Q(sum(tab),den)
            for i in range(k):
                before = Q(sum(tab),len(tab))
                tab = tab[:len(tab)//2]
                diff = before-Q(sum(tab),len(tab))
                assert diff<=Q(1,2)
                maxima[i] = max(maxima[i],diff)
            assert tab==[0,0] and init<=Q(k,2)
            q += 1
        emit('all one-sided predicates',blocks=k,tests=q,max_increments=list(map(str,maxima)))
    # All maps of one input bit to two outputs, with a single optional tail.
    maps = list(product(range(4),repeat=2))
    for k in (1,2,3,4,5,6):
        covered = set()
        for G in maps:
            tuples = set(product(G,repeat=k))
            assert len(tuples)<=2**k
            covered.update(tuples)
        assert Q(len(covered),4**k)<=len(maps)*Q(1,2**k)
        emit('universal image union',maps=len(maps),blocks=k,covered=len(covered),total=4**k)


def parameters():
    for gamma,a,u in product((Q(1,2),Q(1,7)),(Q(1,3),Q(1,8)),(1,5,30)):
        rho = gamma/(6*u)
        tau = 4*u*rho
        alpha = Q(1,10)
        theta = kappa = rho*alpha*a/2
        delta = kappa/2
        assert 3*u*rho<tau<gamma and theta<rho*alpha*a
        assert kappa<min(3*rho/4,rho*alpha*a) and 0<delta<min(gamma,kappa)
        emit('exponent order',gamma=str(gamma),a=str(a),u=u,rho=str(rho),alpha=str(alpha),
             theta=str(theta),delta=str(delta))


if __name__=="__main__":
    geometry()
    labels()
    product_images()
    parameters()
