"""Finite audit of all codes, detailed balance, and the two flag directions."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, factorial
from random import Random
import json
import jump as j
import flagged as fl


def evaluate(n, w):
    p = tuple(range(n))
    for a,b in reversed(w):
        p = tuple(b if x==a else a if x==b else x for x in p)
    return p


def identities(n, m):
    edges = list(combinations(range(n), 2))
    # Meet at a permutation after the first half.
    buckets = defaultdict(list)
    for u in product(edges, repeat=m//2):
        buckets[evaluate(n,u)].append(u)
    for v in product(edges, repeat=m-m//2):
        for u in buckets[evaluate(n,v)]:
            yield u+v[::-1]


def cap_words(n, r, k):
    words = {w for w in identities(n,r) if max(map(len,j.groups(w)))<=2*k}
    table = j.Caps(n,r//2,k)
    codes = Counter(table.decode(tuple(range(n)),r//2,i) for i in range(table.size))
    skipped = codes.pop(None,0)
    assert codes == Counter(words)
    return dict(n=n,r=r,k=k,padded=table.size,valid=len(words),skipped=skipped)


def component_audit():
    rows = []
    for k,v in [(1,2),(2,2),(2,3),(3,3),(3,4)]:
        words = {w for w in identities(v,2*k)
                 if len(j.support(w))==v and len(j.groups(w))==1}
        codes = Counter(j.component(tuple(range(v)),k,i) for i in range(j.component_size(k,v)))
        skipped = codes.pop(None,0)
        assert Counter(words)==codes
        rows.append(dict(k=k,v=v,valid=len(words),skipped=skipped))
    return rows


def kernel(n,m,cap,budget,anchor=False,cutoff=None):
    if anchor:
        # The two fixed slots are nonadjacent. Use the other four as a fiber.
        words = [((4,5),)+w[:2]+((4,5),)+w[2:] for w in identities(4,4)]
    else:
        words = list(identities(n,m))
    states = set(words)
    fibers = {w:j.Fiber(n,w,budget,cap,cutoff=cutoff) for w in words}
    rows = {}
    widths = Counter()
    cached = {}
    for w,f in fibers.items():
        row = Counter({w:F(1,2)})
        if anchor:
            # Test the two macro branches conditional on the frozen exterior.
            row[w]+=F(1,4)
        else:
            for i in range(m-1):
                opt = j.pairs(range(n), *w[i:i+2])
                for ab in opt:
                    row[w[:i]+ab+w[i+2:]]+=F(1,4*(m-1)*len(opt))
        if f.mode in ('cap','arrival'):
            tab = j.Caps(len(f.labels),f.r//2,cap)
            denom = max(f.D,tab.size)
            if f.mode not in cached:
                counts = Counter(f.target(tab,i) for i in range(denom))
                fallback = counts.pop(None,0)
                branch = Counter({y:F(c,8*denom) for y,c in counts.items()})
                if fallback:
                    for i in range(f.D):
                        branch[f.landing(i)]+=F(fallback,8*denom*f.D)
                assert all(fibers[y].pos == f.pos for y in branch)
                assert all(fibers[y].mode in ('cap','arrival') for y in branch)
                if f.mode=='cap':
                    assert f.D>=tab.size
                    assert all(fibers[y].mode=='arrival' for y in branch)
                cached[f.mode]=branch
            row.update(cached[f.mode])
        else:
            row[w]+=F(1,8)
        out = f.scatter()
        for y in out:
            row[y]+=F(1,8*len(out))
        if f.mode=='arrival':
            assert sum(fibers[y].mode=='arrival' for y in out)*2<=len(out)
        assert sum(row.values())==1 and set(row)<=states
        for y in row:
            widths[sum(a!=b for a,b in zip(w,y))]+=1
        rows[w]=row
    assert max(widths)<=budget
    assert all(rows[y][w]==p for w,row in rows.items() for y,p in row.items())
    # Symmetry and row sums check every single output mass, hence every statistic.
    assert all(evaluate(n,w)==tuple(range(n)) for w in words)
    exits = [sum(p for y,p in rows[w].items() if fibers[y].mode!='cap')
             for w in words if fibers[w].mode=='cap']
    if exits:
        assert min(exits)>=F(1,8)
    return dict(n=n,m=m,K=cap,budget=budget,frozen=anchor,cutoff=cutoff,words=len(words),
                classes=Counter(f.mode for f in fibers.values()),directed_entries=sum(widths.values()),
                max_changed=max(widths),minimum_cap_exit=str(min(exits)) if exits else None)


class Replay:
    def __init__(self,tape):
        self.it = iter(tape)
    def randrange(self,n):
        x = next(self.it)
        assert 0<=x<n
        return x


def thinning():
    w=((0,1),(0,1),(2,3),(2,3))
    for coin in (6,7):
        for i in range(1,4):
            assert j.step(4,w,4,1,Replay([coin,i]),extra_period=4)==w
    for i in range(j.Fiber(4,w,4,1).D):
        assert j.step(4,w,4,1,Replay([6,0,i]),extra_period=4)==j.step(4,w,4,1,Replay([6,i]))
    width=2*fl.direct.threshold(4)
    old=w*(width//2)
    for i in range(1,width):
        assert fl.step(4,old,width,Replay([3,i]),extra_period=width)==old
    # Current test succeeds with no completion call after four diagonal marks.
    holds=[v for i in range(width//8) for v in (0,i%4)]
    assert fl.step(4,old,width,Replay([3,0,0]+holds),extra_period=width)==old


def flag_count(n,t):
    # All choices of the marking pilot, for every input of length t.
    # Bypass repeated-list failure by supplying three constant lists.
    edges = list(combinations(range(n),2))
    hist = Counter()
    for w in product(edges,repeat=t):
        total = F()
        for choices in product(range(n+2),repeat=t):
            tape = []
            wt = F(1)
            for x in choices:
                if x<n:
                    tape.extend((0,x))
                    wt*=F(1,n*n)
                else:
                    tape.extend((1,x-n))
                    wt*=F(n-1,2*n)
            if fl.flag(n,w+(edges[0],)*(3*t),t,Replay(tape)):
                total+=wt
        hist[total]+=1
    dist = [F(1)]+[F()]*n
    for _ in range(t):
        new = [F()]*(n+1)
        for k,w in enumerate(dist):
            p = F((n-k)*(k+1),n*n)
            new[k]+=w*(1-p)
            if k<n:
                new[k+1]+=w*p
        dist = new
    assert sum(p*c for p,c in hist.items())/len(edges)**t==1-dist[n]
    return {str(p):c for p,c in sorted(hist.items())}


def raw_trials():
    # An exact toy homogeneous-mass completion trial at n=3.
    # Each fixed product of correct parity has 3^(r-1) spellings for r>=1.
    n=3
    states=list(identities(3,4))
    total_bad=0
    passed=0
    for x,y in product(states,repeat=2):
        a,b = int(x[0]==x[1]), int(y[0]==y[1])
        prefix = F(1,9)
        tail = F(1,3)
        forward=(F(a,len(states))+b*prefix*tail)/2
        backward=(F(b,len(states))+a*prefix*tail)/2
        assert forward==backward
        passed+=1
        total_bad+=int(a!=b)
    return dict(symmetric_entries=passed,one_sided_mismatches=total_bad)


def run(seed):
    rng=Random(seed)
    n=4
    states=list(identities(n,6))
    changes = Counter()
    for _ in range(500):
        w=rng.choice(states)
        y=j.step(n,w,6,2,rng)
        assert evaluate(n,y)==tuple(range(n))
        changes['sparse']+=int(y!=w)
    width = 2*fl.direct.threshold(n)
    for _ in range(600):
        # A constant old word stresses the flag. The independent pilot
        # can still fail, and a raw completion trial can reject.
        w=((0,1),)*(width+2)
        y=fl.attempt(n,w,width,rng)
        assert len(y)==len(w) and y[width:]==w[width:] and evaluate(n,y)==evaluate(n,w)
        changes['long']+=int(y!=w)
    for _ in range(300):
        w=fl.iid_prefix(n,width+2,rng)
        y=fl.step(n,w,width,rng)
        assert len(y)==len(w) and evaluate(n,y)==evaluate(n,w)
        changes['other_endpoints']+=int(y!=w)
    for n in (20,40):
        w = tuple((i,i+1) for i in range(0,n,2) for _ in range(2))
        f = j.Fiber(n,w,n,2)
        assert f.mode=='cap'
        tab = j.Caps(n,n//2,2)
        for _ in range(12):
            y = f.jump(tab,rng)
            assert evaluate(n,y)==tuple(range(n))
            changes['larger_support']+=int(j.Fiber(n,y,n,2).mode=='arrival')
    # Reverse invalid-code rule, and forward refusal if D<M.
    for n,r,k in [(5,8,3),(8,8,2)]:
        w=j.destination(tuple(range(n)),r,3,0)
        D,s,tbl=j.destinations(n,r,k,4*(n+r).bit_length())
        if tbl is not None:
            w=tbl.decode(tuple(range(n)),r,s,0,j.choose)
        else:
            w=j.destination(tuple(range(n)),r,s,0)
        f=j.Fiber(n,w,r,k)
        assert f.mode=='arrival'
        tab=j.Caps(n,r//2,k)
        for _ in range(80):
            y=f.jump(tab,rng)
            assert evaluate(n,y)==tuple(range(n))
            other=j.Fiber(n,y,r,k)
            changes[other.mode]+=1
            if other.mode=='cap' and tab.size>D:
                assert other.target(tab,D)==y
                assert other.target(tab,0)==w
    return dict(seed=seed,**changes)


if __name__=='__main__':
    thinning()
    assert list(identities(2,4))==[((0,1),)*4]
    assert list(identities(3,0))==[()]
    assert not list(identities(3,3))
    assert len(list(identities(3,2)))==3
    print(json.dumps(dict(components=component_audit(),
                     cap=[cap_words(*params) for params in [(4,4,1),(4,6,2),(5,6,2),(6,6,1),(5,8,3)]],
                     kernels=[kernel(*params) for params in
                              [(3,4,1,4),(4,4,1,4),(4,6,2,6),(6,6,1,4,True),(4,4,1,4,False,0),(4,6,2,6,False,0)]],
                     flags=flag_count(3,4),toy=raw_trials(),
                     replays=[run(s) for s in (71,991,1543)]),indent=2,sort_keys=True))
